from __future__ import annotations

import base64
import json
import os
import shutil
import subprocess
import time
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Optional

import httpx
from playwright.sync_api import Page


class PageTransport(ABC):
    """Unified browser transport abstracting Playwright CDP and T3 Code Preview Browser."""

    @property
    @abstractmethod
    def url(self) -> str:
        ...

    @abstractmethod
    def goto(self, url: str) -> None:
        ...

    @abstractmethod
    def evaluate(self, js: str) -> Any:
        ...

    @abstractmethod
    def click(self, selector: str) -> None:
        ...

    @abstractmethod
    def type_text(self, selector: str, text: str, *, clear: bool = True) -> None:
        ...

    @abstractmethod
    def press(self, key: str) -> None:
        ...

    @abstractmethod
    def upload_files(self, selector: str, paths: list[Path]) -> None:
        ...

    @abstractmethod
    def download_media_url(self, media_url: str, output_path: Path) -> Path:
        ...

    @abstractmethod
    def download_via_click(self, trigger_js: str, output_path: Path, *, timeout_sec: float = 120.0) -> Path:
        """Execute trigger_js that initiates a browser file download and save it to output_path."""
        ...

    @abstractmethod
    def screenshot(self, output_path: Path) -> Optional[Path]:
        ...


class PlaywrightTransport(PageTransport):
    """Playwright CDP transport connected to local desktop Chrome."""

    def __init__(self, page: Page):
        self.page = page

    @property
    def url(self) -> str:
        return self.page.url or ""

    def goto(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded", timeout=60000)

    def evaluate(self, js: str) -> Any:
        return self.page.evaluate(js.strip())

    def click(self, selector: str) -> None:
        loc = self.page.locator(selector).first
        loc.wait_for(state="visible", timeout=10000)
        loc.click(timeout=10000)

    def type_text(self, selector: str, text: str, *, clear: bool = True) -> None:
        loc = self.page.locator(selector).first
        loc.wait_for(state="visible", timeout=10000)
        loc.click()
        tag = loc.evaluate("el => el.tagName.toLowerCase()")
        if tag in ("textarea", "input"):
            if clear:
                loc.fill("")
            loc.fill(text)
        else:
            if clear:
                self.page.keyboard.press("Control+A")
                self.page.keyboard.press("Backspace")
            self.page.keyboard.insert_text(text)

    def press(self, key: str) -> None:
        self.page.keyboard.press(key)

    def upload_files(self, selector: str, paths: list[Path]) -> None:
        loc = self.page.locator(selector).last
        loc.set_input_files([str(p.resolve()) for p in paths])

    def upload_via_trigger(self, tag_js: str, paths: list[Path]) -> None:
        abs_paths = [str(p.resolve()) for p in paths]
        if self.page.locator("input[type='file']").count() > 0:
            self.page.locator("input[type='file']").last.set_input_files(abs_paths)
            return
        tagged = bool(self.evaluate(tag_js))
        if not tagged:
            raise RuntimeError("在 Google Flow 素材弹窗中未找到「上传媒体」按钮。")
        btn = self.page.locator("[data-fs-upload-btn='1']").first
        btn.wait_for(state="visible", timeout=5000)
        with self.page.expect_file_chooser(timeout=10000) as fc_info:
            btn.click(timeout=5000)
        fc_info.value.set_files(abs_paths)

    def download_media_url(self, media_url: str, output_path: Path) -> Path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        if media_url.startswith("blob:"):
            b64_data: str = self.page.evaluate(
                """async (url) => {
                    const resp = await fetch(url);
                    const buf = await resp.arrayBuffer();
                    const bytes = new Uint8Array(buf);
                    let bin = '';
                    for (let i = 0; i < bytes.length; i += 0x8000) {
                        bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
                    }
                    return btoa(bin);
                }""",
                media_url,
            )
            output_path.write_bytes(base64.b64decode(b64_data))
            return output_path

        resp = self.page.context.request.get(media_url, timeout=180000)
        if not resp.ok:
            raise RuntimeError(f"下载生成结果失败 (HTTP {resp.status}): {media_url[:100]}")
        output_path.write_bytes(resp.body())
        return output_path

    def download_via_click(self, trigger_js: str, output_path: Path, *, timeout_sec: float = 120.0) -> Path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with self.page.expect_download(timeout=int(timeout_sec * 1000)) as dl_info:
            self.evaluate(trigger_js)
        dl_info.value.save_as(str(output_path))
        return output_path

    def screenshot(self, output_path: Path) -> Optional[Path]:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        self.page.screenshot(path=str(output_path))
        return output_path


class T3PreviewTransport(PageTransport):
    """Transport backed by T3 Code's built-in shared preview browser via T3_ACP_MCP_CALL."""

    def __init__(self, tab_id: Optional[str] = None, flow_url: str = "https://flow.google.com"):
        self.cmd = os.environ.get("T3_ACP_MCP_CALL", "")
        if not self.cmd:
            raise RuntimeError("当前环境未检测到 T3_ACP_MCP_CALL，无法使用 T3 内置浏览器后端。")
        self.flow_url = flow_url
        self.tab_id = tab_id or self._discover_flow_tab()

    def _call(self, tool: str, payload: dict[str, Any]) -> dict[str, Any]:
        proc = subprocess.run(
            [self.cmd, tool, "-"],
            input=json.dumps(payload, ensure_ascii=True),
            text=True,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"T3 Preview tool `{tool}` 调用失败: {proc.stderr or proc.stdout}")
        data = json.loads(proc.stdout)
        if data.get("isError"):
            raise RuntimeError(f"T3 Preview tool `{tool}` 返回错误: {data}")
        return data

    def _discover_flow_tab(self) -> str:
        st = self._call("preview_status", {}).get("structuredContent") or {}
        tabs = st.get("tabs") or []
        # Only reuse tabs we are allowed to control (ownedByCaller or unclaimed)
        controllable = [
            t for t in tabs if t.get("ownedByCaller") is True or t.get("owner") in (None, "unclaimed")
        ]
        for t in controllable:
            u = (t.get("url") or "").lower()
            if "flow.google.com" in u or ("labs.google" in u and "flow" in u):
                return str(t["tabId"])
        # Inherit the URL of any existing Flow tab (e.g., opened before a server restart) into a fresh owned tab
        target_url = self.flow_url
        for t in tabs:
            u = str(t.get("url") or "")
            if "flow.google.com" in u.lower():
                target_url = u
                break
        opened = (
            self._call(
                "preview_open",
                {"url": target_url, "open": False, "reuseExistingTab": False, "profileId": "default"},
            ).get("structuredContent")
            or {}
        )
        if opened.get("tabId"):
            return str(opened["tabId"])
        raise RuntimeError("未在 T3 内置浏览器中打开或找到可用的 Google Flow 标签页。")

    @property
    def url(self) -> str:
        return str(self.evaluate("location.href") or "")

    def goto(self, url: str) -> None:
        self._call("preview_navigate", {"tabId": self.tab_id, "url": url})

    def evaluate(self, js: str) -> Any:
        res = self._call("preview_evaluate", {"tabId": self.tab_id, "expression": js.strip()})
        sc = res.get("structuredContent") or {}
        return sc.get("value")

    def click(self, selector: str) -> None:
        # Use direct DOM click inside the page so automation never stalls when the T3 preview drawer is hidden/minimized
        ok = bool(
            self.evaluate(
                f"""(() => {{
                    const el = document.querySelector({json.dumps(selector)});
                    if (!el) return false;
                    el.scrollIntoView({{ block: 'center', inline: 'nearest' }});
                    if (typeof el.focus === 'function') el.focus();
                    el.click();
                    return true;
                }})()"""
            )
        )
        if not ok:
            raise RuntimeError(f"T3 Preview 页面未找到可点击元素: {selector}")

    def type_text(self, selector: str, text: str, *, clear: bool = True) -> None:
        ok = bool(
            self.evaluate(
                f"""(() => {{
                    const el = document.querySelector({json.dumps(selector)});
                    if (!el) return false;
                    el.scrollIntoView({{ block: 'center', inline: 'nearest' }});
                    el.focus();
                    const tag = el.tagName.toLowerCase();
                    const textVal = {json.dumps(text)};
                    if (tag === 'textarea' || tag === 'input') {{
                        if ({json.dumps(clear)}) el.value = '';
                        el.value = ({json.dumps(clear)} ? '' : el.value) + textVal;
                        el.dispatchEvent(new Event('input', {{ bubbles: true }}));
                        el.dispatchEvent(new Event('change', {{ bubbles: true }}));
                        return true;
                    }}
                    if ({json.dumps(clear)}) {{
                        document.execCommand('selectAll', false, null);
                        document.execCommand('delete', false, null);
                    }}
                    document.execCommand('insertText', false, textVal);
                    el.dispatchEvent(new InputEvent('input', {{ bubbles: true, inputType: 'insertText', data: textVal }}));
                    return true;
                }})()"""
            )
        )
        if not ok:
            raise RuntimeError(f"T3 Preview 页面未找到文本输入框: {selector}")

    def press(self, key: str) -> None:
        self._call("preview_act", {"tabId": self.tab_id, "action": "press", "key": key, "timeoutMs": 5000})

    def upload_files(self, selector: str, paths: list[Path]) -> None:
        abs_paths = [str(p.resolve()) for p in paths]
        for key in ("selector", "locator"):
            try:
                self._call(
                    "preview_act",
                    {
                        "tabId": self.tab_id,
                        "action": "upload",
                        key: selector,
                        "paths": abs_paths,
                        "timeoutMs": 8000,
                    },
                )
                return
            except Exception:
                continue
        # Fallback: inject File objects via DataTransfer in chunks (works even when preview panel is hidden)
        self.evaluate("window.__fs_uploads = []; true;")
        for p in paths:
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            self.evaluate("window.__fs_b64 = ''; true;")
            chunk = 50000
            for off in range(0, len(b64), chunk):
                self.evaluate(f"window.__fs_b64 += {json.dumps(b64[off:off + chunk])}; true;")
            mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
            self.evaluate(
                f"""(() => {{
                    const bin = atob(window.__fs_b64);
                    const arr = new Uint8Array(bin.length);
                    for (let i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
                    window.__fs_uploads.push(new File([arr], {json.dumps(p.name)}, {{ type: {json.dumps(mime)} }}));
                    window.__fs_b64 = '';
                    return window.__fs_uploads.length;
                }})()"""
            )
        ok = bool(
            self.evaluate(
                f"""(() => {{
                    const inputs = Array.from(document.querySelectorAll({json.dumps(selector)}));
                    const inp = inputs[inputs.length - 1];
                    if (!inp) return false;
                    const dt = new DataTransfer();
                    for (const f of window.__fs_uploads) dt.items.add(f);
                    inp.files = dt.files;
                    inp.dispatchEvent(new Event('input', {{ bubbles: true }}));
                    inp.dispatchEvent(new Event('change', {{ bubbles: true }}));
                    window.__fs_uploads = [];
                    return true;
                }})()"""
            )
        )
        if not ok:
            raise RuntimeError(f"上传素材失败，未找到文件输入框: {selector}")

    def download_media_url(self, media_url: str, output_path: Path) -> Path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        # Fast path for signed GCS / public CDN URLs that do not require browser cookies
        if media_url.startswith(("http://", "https://")) and "flow.google.com/asb/" not in media_url:
            try:
                with httpx.Client(follow_redirects=True, timeout=120.0) as client:
                    resp = client.get(media_url)
                ctype = (resp.headers.get("content-type") or "").lower()
                if resp.status_code == 200 and len(resp.content) > 2048 and "text/html" not in ctype:
                    output_path.write_bytes(resp.content)
                    return output_path
            except Exception:
                pass

        total_len = self.evaluate(
            f"""(async () => {{
                const resp = await fetch({json.dumps(media_url)});
                if (!resp.ok) throw new Error('HTTP ' + resp.status);
                const buf = await resp.arrayBuffer();
                const bytes = new Uint8Array(buf);
                let bin = '';
                for (let i = 0; i < bytes.length; i += 0x8000) {{
                    bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
                }}
                window.__fs_dl = btoa(bin);
                return window.__fs_dl.length;
            }})()"""
        )
        pieces: list[str] = []
        chunk = 58000
        for offset in range(0, int(total_len), chunk):
            part = self.evaluate(f"window.__fs_dl.slice({offset}, {offset + chunk})")
            pieces.append(str(part or ""))
        self.evaluate("window.__fs_dl = ''; true;")
        output_path.write_bytes(base64.b64decode("".join(pieces)))
        return output_path

    def download_via_click(self, trigger_js: str, output_path: Path, *, timeout_sec: float = 120.0) -> Path:
        st_before = self._call("preview_status", {"tabId": self.tab_id}).get("structuredContent") or {}
        before_paths = {
            str(d.get("path") or "")
            for d in (st_before.get("downloads") or [])
            if d.get("path")
        }
        self.evaluate(trigger_js)
        start_ts = time.time()
        last_log = -30
        deadline = start_ts + timeout_sec
        while time.time() < deadline:
            time.sleep(2.5)
            st = self._call("preview_status", {"tabId": self.tab_id}).get("structuredContent") or {}
            for d in reversed(st.get("downloads") or []):
                p = str(d.get("path") or "")
                size = int(d.get("sizeBytes") or 0)
                if p and p not in before_paths and size > 0 and Path(p).is_file():
                    output_path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(p, output_path)
                    return output_path
            elapsed = int(time.time() - start_ts)
            if elapsed - last_log >= 30:
                print(f"  [下载等待] 正在等待云端高清重塑与浏览器落盘... ({elapsed}s / {int(timeout_sec)}s)", flush=True)
                last_log = elapsed
        raise TimeoutError(f"等待浏览器下载视频文件超时 (>{int(timeout_sec)}s)。")

    def screenshot(self, output_path: Path) -> Optional[Path]:
        # Best-effort snapshot without failing if desktop preview isn't currently producing frames
        try:
            self._call("preview_snapshot", {"tabId": self.tab_id, "includeImage": False})
        except Exception:
            pass
        return None


def is_t3_preview_available() -> bool:
    if not os.environ.get("T3_ACP_MCP_CALL"):
        return False
    try:
        proc = subprocess.run(
            [os.environ["T3_ACP_MCP_CALL"], "preview_status", "-"],
            input="{}",
            text=True,
            capture_output=True,
            encoding="utf-8",
            timeout=5,
            check=False,
        )
        if proc.returncode != 0:
            return False
        data = json.loads(proc.stdout)
        return bool((data.get("structuredContent") or {}).get("available"))
    except Exception:
        return False
