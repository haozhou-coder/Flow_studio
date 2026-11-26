from __future__ import annotations

import hashlib
import json
import re
import time
from io import BytesIO
from pathlib import Path
from typing import Any, Optional

import yaml
from PIL import Image
from rich.console import Console

from flow_studio.browser.transport import PageTransport

console = Console()


class FlowAutomationError(RuntimeError):
    """Raised when Google Flow UI automation fails or Flow reports a generation error."""


class GoogleFlowDriver:
    """Live-calibrated 2026 Google Flow driver supporting both Playwright CDP and T3 Preview Browser."""

    def __init__(
        self,
        transport: PageTransport,
        selectors_path: Path,
        *,
        debug_dir: Path,
        generation_timeout_sec: int = 300,
    ):
        self.t = transport
        self.selectors_path = selectors_path
        self.selectors: dict[str, Any] = yaml.safe_load(selectors_path.read_text(encoding="utf-8"))
        self.debug_dir = debug_dir
        self.debug_dir.mkdir(parents=True, exist_ok=True)
        self.generation_timeout_sec = generation_timeout_sec
        # Track the option label of recently generated keyframes in this project so Frames-to-Video can attach directly
        self.generated_asset_labels: dict[str, str] = {}
        # Track MD5 hashes of previously saved frames/plates in this episode so stale/reloaded Flow tiles are never saved as duplicates
        self.known_image_hashes: set[str] = set()

    def register_known_image(self, path: Path) -> None:
        if path.is_file():
            self.known_image_hashes.add(hashlib.md5(path.read_bytes()).hexdigest())

    def _has_save_error_banner(self) -> bool:
        return bool(
            self.t.evaluate(
                """(() => {
                    const txt = document.body ? (document.body.innerText || '') : '';
                    return /未能保存部分工作内容|请刷新并重试|Failed to save|refresh and try again/i.test(txt);
                })()"""
            )
        )

    def _recover_if_save_error(self) -> bool:
        if not self._has_save_error_banner():
            return False
        console.print("[yellow]  检测到 Google Flow 提示「未能保存部分工作内容」，正在自动刷新页面恢复...[/yellow]")
        self.t.goto(self.t.url)
        time.sleep(2.5)
        self._wait_for_textbox(timeout_sec=30.0)
        return True

    # ------------------------------------------------------------------
    # Transport-agnostic DOM primitives
    # ------------------------------------------------------------------
    def _cfg(self, section: str, key: str) -> list[str]:
        return list(self.selectors.get(section, {}).get(key, []))

    def _tag_visible_element(self, selector: str, attr: str = "data-fs-click") -> bool:
        """Resolve either pure CSS or Playwright :has-text()/:text-is() selector to one visible DOM node."""
        m_text_is = re.match(r"^(.*?):text-is\((['\"])(.*?)\2\)$", selector.strip())
        m_has_text = re.match(r"^(.*?):has-text\((['\"])(.*?)\2\)$", selector.strip())
        if m_text_is:
            base_css = m_text_is.group(1).strip() or "*"
            needle = m_text_is.group(3)
            mode = "exact"
        elif m_has_text:
            base_css = m_has_text.group(1).strip() or "*"
            needle = m_has_text.group(3)
            mode = "includes"
        else:
            base_css = selector.strip()
            needle = None
            mode = "css"

        return bool(
            self.t.evaluate(
                f"""(() => {{
                    document.querySelectorAll("[{attr}]").forEach(el => el.removeAttribute("{attr}"));
                    const els = Array.from(document.querySelectorAll({json.dumps(base_css)}));
                    const mode = {json.dumps(mode)};
                    const needle = {json.dumps(needle)};
                    const found = els.find(el => {{
                        const r = el.getBoundingClientRect();
                        const s = getComputedStyle(el);
                        if (!(r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none')) return false;
                        if (mode === 'css') return true;
                        const txt = (el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim();
                        if (mode === 'exact') return txt === needle;
                        return txt.toLowerCase().includes(needle.toLowerCase());
                    }});
                    if (!found) return false;
                    found.setAttribute("{attr}", "1");
                    return true;
                }})()"""
            )
        )

    def _is_visible(self, selector: str) -> bool:
        try:
            return self._tag_visible_element(selector, attr="data-fs-vis")
        except Exception:
            return False

    def _click_first(self, selectors: list[str], *, label: str, required: bool = True) -> bool:
        last_err: Optional[Exception] = None
        for sel in selectors:
            try:
                if not self._tag_visible_element(sel, attr="data-fs-click"):
                    continue
                self.t.click("[data-fs-click='1']")
                return True
            except Exception as exc:
                last_err = exc
                continue
        if required:
            self._capture_debug(f"missing_{label}")
            raise FlowAutomationError(
                f"未能在 Google Flow 页面找到并点击 [{label}]。候选选择器：{selectors}；最后错误：{last_err}"
            )
        return False

    def _dismiss_overlays(self) -> None:
        for _ in range(4):
            has_overlay = bool(
                self.t.evaluate(
                    """(() => {
                        const ov = Array.from(document.querySelectorAll("[role='dialog'],[role='menu'],[role='listbox'],.cdk-overlay-pane,.cdk-overlay-backdrop-showing"))
                          .find(el => {
                              const r = el.getBoundingClientRect();
                              return r.width > 0 && r.height > 0;
                          });
                        return !!ov;
                    })()"""
                )
            )
            if not has_overlay:
                break
            self.t.press("Escape")
            time.sleep(0.25)

    def _capture_debug(self, tag: str) -> Optional[Path]:
        return self.t.screenshot(self.debug_dir / f"{tag}_{int(time.time())}.png")

    def _wait_for_textbox(self, timeout_sec: float = 25.0) -> None:
        deadline = time.time() + timeout_sec
        while time.time() < deadline:
            if self._is_visible("div[role='textbox'][contenteditable='true']"):
                return
            time.sleep(0.5)
        self._capture_debug("no_textbox")
        raise FlowAutomationError("进入 Google Flow 项目超时，未检测到提示词输入框。")

    # ------------------------------------------------------------------
    # Workspace & Project lifecycle
    # ------------------------------------------------------------------
    def ensure_ready(self, wait_timeout_sec: int = 300) -> None:
        deadline = time.time() + wait_timeout_sec
        notified = False
        reloaded_stuck = False
        while time.time() < deadline:
            probe = self.t.evaluate(
                """(() => {
                    const tb = document.querySelector("div[role='textbox'][contenteditable='true']");
                    const hasTb = !!(tb && tb.getBoundingClientRect().width > 0);
                    const btns = Array.from(document.querySelectorAll("button"));
                    const hasNewProj = btns.some(b => /新建项目|New project/i.test(b.innerText || '') && b.getBoundingClientRect().width > 0);
                    const inProjectShell = /\\/project\\//.test(location.href) && (
                        !!document.querySelector("button[aria-label='添加媒体菜单'], button[aria-label='首页']")
                        || (document.body.innerText || '').includes('ULTRA')
                    );
                    return { hasTb, hasNewProj, inProjectShell, href: location.href };
                })()"""
            ) or {}
            href = str(probe.get("href") or "")
            if (probe.get("hasTb") or probe.get("hasNewProj")) and "accounts.google.com" not in href.lower():
                return
            # Self-heal if Flow's project page is stuck in a drag-drop overlay or unhydrated view without composer
            if probe.get("inProjectShell") and not probe.get("hasTb") and not reloaded_stuck:
                reloaded_stuck = True
                console.print("[yellow]检测到 Flow 项目页输入栏被浮层遮挡或未挂载，正在自动刷新恢复...[/yellow]")
                self.t.goto(href)
                time.sleep(2.5)
                continue
            if not notified:
                console.print(
                    "[bold yellow]检测到尚未进入 Google Flow 工作区，请在浏览器中完成登录...[/bold yellow]"
                )
                notified = True
            time.sleep(2.0)
        raise TimeoutError("等待登录 Google Flow 超时。")

    def rename_current_project(self, project_name: str) -> bool:
        """Enforce standardized Google Flow project naming (e.g. wuwa_day03_120s_kf) in the top header bar."""
        target = project_name.strip()
        if not target:
            return False
        try:
            cur_val = str(
                self.t.evaluate("document.querySelector('flow-navigation-header input')?.value || ''") or ""
            ).strip()
            if cur_val == target:
                return True
            if not self._is_visible("flow-navigation-header input"):
                return False
            self.t.type_text("flow-navigation-header input", target, clear=True)
            time.sleep(0.3)
            self.t.press("Enter")
            time.sleep(0.5)
            self.t.evaluate("document.querySelector('flow-navigation-header input')?.blur(); true;")
            time.sleep(0.4)
            updated = str(
                self.t.evaluate("document.querySelector('flow-navigation-header input')?.value || ''") or ""
            ).strip()
            if updated == target:
                console.print(f"[green]✓ Flow 项目已规范重命名为：{target}[/green]")
                return True
        except Exception as exc:
            console.print(f"[yellow]Flow 项目自动重命名跳过（{exc}）[/yellow]")
        return False

    def open_or_create_project(self, project_url: Optional[str] = None, *, project_name: Optional[str] = None) -> str:
        self.ensure_ready()
        if project_url:
            if self.t.url.rstrip("/") != project_url.rstrip("/"):
                console.print(f"[cyan]正在打开指定 Google Flow 项目：{project_url}[/cyan]")
                self.t.goto(project_url)
                time.sleep(1.5)
            self._wait_for_textbox()
            if project_name:
                self.rename_current_project(project_name)
            return self.t.url

        if self._is_visible("div[role='textbox'][contenteditable='true']"):
            console.print(f"[green]复用当前已打开的 Google Flow 项目：{self.t.url}[/green]")
            if project_name:
                self.rename_current_project(project_name)
            return self.t.url

        console.print("[cyan]正在新建 Google Flow 项目...[/cyan]")
        self._click_first(self._cfg("project", "new_project_button"), label="new_project_button")
        self._wait_for_textbox(timeout_sec=30.0)
        time.sleep(1.0)
        if project_name:
            self.rename_current_project(project_name)
        console.print(f"[green]项目已就绪：{self.t.url}[/green]")
        return self.t.url

    # ------------------------------------------------------------------
    # Unified 2026 Settings Popover (`设置触发器`)
    # ------------------------------------------------------------------
    def _click_radio_matching(self, pattern_js: str) -> Optional[str]:
        return self.t.evaluate(
            f"""(() => {{
                const radios = Array.from(document.querySelectorAll("button[role='radio']"));
                const el = radios.find(b => {{
                    const r = b.getBoundingClientRect();
                    return r.width > 0 && {pattern_js}.test((b.innerText || '').trim());
                }});
                if (!el) return null;
                if (el.getAttribute('aria-checked') !== 'true') el.click();
                return (el.innerText || '').replace(/\\s+/g, ' ').trim();
            }})()"""
        )

    def configure_flow_settings(
        self,
        *,
        media_kind: str,  # "image" | "video"
        video_input_mode: Optional[str] = None,  # "frames" | "ingredients"
        model: Optional[str] = None,
        aspect_ratio: str = "16:9",
        resolution: Optional[str] = None,  # "360p" | "720p" | "1080p"
        thinking_level: str = "deep",  # "low" | "medium" | "high" | "deep"
        outputs: int = 1,
    ) -> dict[str, Any]:
        """Configure Flow's unified settings popover (Media -> Sub-mode -> Aspect -> Model -> Resolution/Thinking -> Count)."""
        self._dismiss_overlays()
        # If Google Flow opened in 'Flow 智能体' (Agent) mode, toggle it off so manual '设置触发器' appears
        if not self._is_visible("button[aria-label='设置触发器']") and not self._is_visible("button[aria-label*='Settings' i]"):
            toggled = bool(
                self.t.evaluate(
                    """(() => {
                        const btn = document.querySelector("button[aria-label='Flow 智能体']")
                          || Array.from(document.querySelectorAll("button")).find(b => b.getBoundingClientRect().width > 0 && /Flow Agent|Flow 智能体/i.test(b.getAttribute('aria-label') || ''));
                        if (btn) { btn.click(); return true; }
                        return false;
                    })()"""
                )
            )
            if toggled:
                console.print("[dim]  已自动关闭 Flow 智能体模式，切回手动顶配参数面板[/dim]")
                time.sleep(0.6)
        self._click_first(self._cfg("composer", "settings_button"), label="settings_button")
        time.sleep(0.45)

        applied: dict[str, Any] = {}
        try:
            # 1. Image vs Video
            if media_kind == "image":
                applied["media"] = self._click_radio_matching("/图片|Image/i")
            else:
                applied["media"] = self._click_radio_matching("/视频|Video/i")
            time.sleep(0.35)

            # 2. Video sub-mode: Frames ('帧') vs Ingredients ('素材')
            if media_kind == "video" and video_input_mode:
                if video_input_mode == "frames":
                    applied["submode"] = self._click_radio_matching("/帧|Frames/i")
                elif video_input_mode == "ingredients":
                    applied["submode"] = self._click_radio_matching("/素材|Ingredients/i")
                time.sleep(0.3)

            # 3. Aspect ratio
            applied["aspect"] = self._click_radio_matching(f"/{aspect_ratio.replace(':', ':')}/")
            time.sleep(0.2)

            # 4. Model selection via button[aria-label='选择模型系列']
            if model:
                cur_model = self.t.evaluate(
                    """(() => {
                        const btn = document.querySelector("button[aria-label='选择模型系列']")
                          || Array.from(document.querySelectorAll("button")).find(b => b.getBoundingClientRect().width > 0 && /arrow_drop_down/.test(b.innerText||'') && /(Nano|Omni|Veo|Imagen)/i.test(b.innerText||''));
                        return btn ? (btn.innerText || '').trim() : null;
                    })()"""
                )
                if cur_model and model.lower() not in cur_model.lower():
                    self._click_first(self._cfg("composer", "model_dropdown"), label="model_dropdown", required=False)
                    time.sleep(0.4)
                    picked = self.t.evaluate(
                        f"""(() => {{
                            const target = {json.dumps(model.lower())};
                            const items = Array.from(document.querySelectorAll("[role='menu'] button, [role='menuitem'], [role='option'], .cdk-overlay-pane button"));
                            const match = items.find(el => el.getBoundingClientRect().width > 0 && (el.innerText || '').toLowerCase().includes(target));
                            if (match) {{ match.click(); return (match.innerText || '').replace(/\\s+/g, ' ').trim(); }}
                            return null;
                        }})()"""
                    )
                    applied["model"] = picked or cur_model
                    time.sleep(0.35)
                else:
                    applied["model"] = cur_model

            # 5. Resolution (Video mode: 360p / 720p / 1080p) or Thinking level (Image mode: 深入透彻 -> 高)
            if media_kind == "video" and resolution:
                applied["resolution"] = self._click_radio_matching(f"/{resolution}/i")
                time.sleep(0.2)
            elif media_kind == "image":
                if thinking_level == "deep":
                    applied["thinking"] = (
                        self._click_radio_matching("/深入透彻|Deep|Thorough/i")
                        or self._click_radio_matching("/^高$|^High$/i")
                    )
                elif thinking_level == "high":
                    applied["thinking"] = self._click_radio_matching("/^高$|^High$/i")
                elif thinking_level == "medium":
                    applied["thinking"] = self._click_radio_matching("/^中$|^Medium$/i")
                else:
                    applied["thinking"] = self._click_radio_matching("/^低$|^Low$/i")
                time.sleep(0.2)

            # 6. Output count (x1..x4)
            applied["count"] = self._click_radio_matching(f"/^x{outputs}$/i")
            time.sleep(0.2)
        finally:
            self._dismiss_overlays()

        console.print(f"[dim]  Flow 参数已应用: {applied}[/dim]")
        return applied

    # ------------------------------------------------------------------
    # Composer cleanup & Asset Library management (zero duplicate uploads)
    # ------------------------------------------------------------------
    def clear_composer(self) -> None:
        """Clear any previously attached chips/frames and leftover prompt text."""
        self._dismiss_overlays()
        # First try Flow's one-click '清除提示' button if visible
        if self._is_visible("button[aria-label='清除提示']"):
            try:
                self.t.click("button[aria-label='清除提示']")
                time.sleep(0.35)
            except Exception:
                pass

        # Remove any remaining attached ingredient/frame chips ('cancel' buttons)
        for _ in range(6):
            removed = bool(
                self.t.evaluate(
                    """(() => {
                        const btn = Array.from(document.querySelectorAll("button[aria-label='素材'], button[aria-label='图片素材'], button[aria-label*='Remove' i]"))
                          .find(b => b.getBoundingClientRect().width > 0 && /cancel/i.test(b.innerText || ''));
                        if (btn) { btn.click(); return true; }
                        return false;
                    })()"""
                )
            )
            if not removed:
                break
            time.sleep(0.25)

    def _list_dialog_option_texts(self) -> list[str]:
        return list(
            self.t.evaluate(
                """(() => {
                    const panes = Array.from(document.querySelectorAll("[role='dialog'], .cdk-overlay-pane"))
                      .filter(el => el.getBoundingClientRect().width > 0);
                    const out = [];
                    for (const pane of panes) {
                        for (const b of pane.querySelectorAll("button[role='option']")) {
                            const txt = (b.innerText || '').replace(/\\s+/g, ' ').trim();
                            if (txt) out.push(txt);
                        }
                    }
                    return out;
                })()"""
            )
            or []
        )

    def _open_asset_dialog(self, *, slot: str = "ingredient") -> None:
        """Open Flow's asset picker dialog via '+' button (ingredient) or '开始'/'结束' slot (frames)."""
        self._dismiss_overlays()
        if slot == "start_frame":
            if not self._click_first(self._cfg("composer", "start_frame_slot"), label="start_frame_slot", required=False):
                self._click_first(self._cfg("composer", "add_asset_button"), label="add_asset_button")
        elif slot == "end_frame":
            self._click_first(self._cfg("composer", "end_frame_slot"), label="end_frame_slot")
        else:
            if not self._click_first(self._cfg("composer", "add_asset_button"), label="add_asset_button", required=False):
                self._click_first(self._cfg("composer", "start_frame_slot"), label="start_frame_slot")
        time.sleep(0.65)

    @staticmethod
    def _matches_flow_label(option_text: str, needle: str) -> bool:
        """Match full substring or Flow's ~32-char ellipsis-truncated prefix safely."""
        opt = option_text.strip().lower()
        nd = needle.rstrip("….").strip().lower()
        if not nd:
            return False
        if nd in opt:
            return True
        # Handle Flow UI truncating long filenames/titles with trailing '…' or '...'
        cleaned_opt = re.sub(r"^(?:image|videocam)\s+", "", opt)
        cleaned_opt = re.sub(r"\s+(?:图片|image|视频|video)$", "", cleaned_opt).strip()
        if cleaned_opt.endswith("…") or cleaned_opt.endswith("..."):
            prefix = cleaned_opt.rstrip("….").strip()
            if len(prefix) >= 12 and nd.startswith(prefix):
                return True
        return False

    def ensure_uploaded_to_project(self, image_paths: list[Path], *, slot: str = "ingredient") -> None:
        """Upload any local images not yet present in the current Flow project's asset library."""
        valid = [p.resolve() for p in image_paths if p.is_file()]
        if not valid:
            return

        self._open_asset_dialog(slot=slot)
        existing = self._list_dialog_option_texts()
        missing = [p for p in valid if not any(self._matches_flow_label(opt, p.name) for opt in existing)]

        if not missing:
            self._dismiss_overlays()
            return

        console.print(f"[dim]  正在上传 {len(missing)} 张新素材至 Flow 项目库: {[p.name for p in missing]}[/dim]")
        tag_upload_js = """(() => {
            document.querySelectorAll("[data-fs-upload-btn]").forEach(el => el.removeAttribute("data-fs-upload-btn"));
            const b = document.querySelector("button[aria-label='上传媒体']")
              || Array.from(document.querySelectorAll(".cdk-overlay-pane button, [role='dialog'] button"))
                .find(el => el.getBoundingClientRect().width > 0 && /上传媒体|Upload media|Upload/i.test((el.getAttribute('aria-label') || '') + ' ' + (el.innerText || '')));
            if (!b) return false;
            b.setAttribute("data-fs-upload-btn", "1");
            return true;
        })()"""
        if hasattr(self.t, "upload_via_trigger"):
            self.t.upload_via_trigger(tag_upload_js, missing)
        else:
            if not self.t.evaluate("document.querySelectorAll(\"input[type='file']\").length"):
                self.t.evaluate(
                    tag_upload_js
                    + "; (() => { const b = document.querySelector(\"[data-fs-upload-btn='1']\"); if (b) b.click(); })()"
                )
                time.sleep(0.6)
            self.t.upload_files("input[type='file']", missing)

        # Wait until EVERY uploaded filename actually appears as a finished canvas tile
        target_names = [p.name.lower() for p in missing]
        deadline = time.time() + 90.0
        while time.time() < deadline:
            time.sleep(1.5)
            loaded_tiles = list(
                self.t.evaluate(
                    """(() => Array.from(document.querySelectorAll("flow-grid-tile-container"))
                        .filter(t => {
                            const img = t.querySelector("img");
                            return img && img.naturalWidth > 0;
                        })
                        .map(t => (t.getAttribute("aria-label") || "").toLowerCase()))()"""
                )
                or []
            )
            if all(any(self._matches_flow_label(tile_lbl, name) for tile_lbl in loaded_tiles) for name in target_names):
                break
        time.sleep(1.0)
        self._dismiss_overlays()

    def _filter_asset_dialog_if_needed(self, needle: str) -> list[str]:
        """Try typing into the asset picker's search input or scrolling its list when an asset isn't in the initial viewport."""
        options = self._list_dialog_option_texts()
        if any(self._matches_flow_label(opt, needle) for opt in options):
            return options

        # 1. Try typing needle into any visible search input inside the asset picker dialog
        search_token = needle.rsplit(".", 1)[0][:24]
        typed = bool(
            self.t.evaluate(
                f"""(() => {{
                    const panes = Array.from(document.querySelectorAll("[role='dialog'], .cdk-overlay-pane"))
                      .filter(el => el.getBoundingClientRect().width > 0);
                    for (const pane of panes) {{
                        const inp = pane.querySelector("input[type='search'], input[type='text'], input[placeholder*='搜索'], input[placeholder*='Search' i], input");
                        if (inp && inp.getBoundingClientRect().width > 0) {{
                            inp.focus();
                            const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
                            setter.call(inp, {json.dumps(search_token)});
                            inp.dispatchEvent(new Event('input', {{ bubbles: true }}));
                            inp.dispatchEvent(new Event('change', {{ bubbles: true }}));
                            return true;
                        }}
                    }}
                    return false;
                }})()"""
            )
        )
        if typed:
            time.sleep(0.55)
            options = self._list_dialog_option_texts()
            if any(self._matches_flow_label(opt, needle) for opt in options):
                return options

        # 2. Fallback: scroll scrollable containers inside the picker dialog to load virtualized items
        for _ in range(5):
            scrolled = bool(
                self.t.evaluate(
                    """(() => {
                        const panes = Array.from(document.querySelectorAll("[role='dialog'], .cdk-overlay-pane"))
                          .filter(el => el.getBoundingClientRect().width > 0);
                        let moved = false;
                        for (const pane of panes) {
                            const candidates = [pane, ...Array.from(pane.querySelectorAll("div, ul, section"))];
                            for (const el of candidates) {
                                if (el.scrollHeight > el.clientHeight + 40 && el.clientHeight > 80) {
                                    const prev = el.scrollTop;
                                    el.scrollTop = Math.min(el.scrollHeight, el.scrollTop + Math.max(300, el.clientHeight * 0.85));
                                    if (el.scrollTop > prev) moved = true;
                                }
                            }
                        }
                        return moved;
                    })()"""
                )
            )
            if not scrolled:
                break
            time.sleep(0.4)
            options = self._list_dialog_option_texts()
            if any(self._matches_flow_label(opt, needle) for opt in options):
                return options
        return options

    def attach_project_asset_by_label(
        self,
        label_substring: str,
        *,
        slot: str = "ingredient",
        require_unique: bool = False,
    ) -> bool:
        """Open asset picker for the requested slot and attach an asset matching label_substring.

        When require_unique=True, returns False cleanly instead of picking an ambiguous duplicate label
        so the caller can upload/match a uniquely named local PNG with zero collision risk.
        """
        self._open_asset_dialog(slot=slot)
        needle = label_substring.rstrip("….").strip().lower()
        options = self._filter_asset_dialog_if_needed(needle)
        exact_matches = [idx for idx, opt in enumerate(options) if opt.strip().lower() == needle]
        sub_matches = [idx for idx, opt in enumerate(options) if self._matches_flow_label(opt, needle)]

        if len(exact_matches) == 1:
            matched_idx = exact_matches[0]
        elif len(sub_matches) == 1:
            matched_idx = sub_matches[0]
        elif len(sub_matches) > 1:
            if require_unique:
                self._dismiss_overlays()
                return False
            matched_idx = sub_matches[0]
        else:
            self._dismiss_overlays()
            if require_unique:
                return False
            raise FlowAutomationError(
                f"在 Google Flow 项目素材库中未找到 '{label_substring}'。当前可见素材：{options[:8]}"
            )

        # Tag the exact matched button[role='option'] across both [role='dialog'] and wide .cdk-overlay-pane
        tagged = bool(
            self.t.evaluate(
                f"""(() => {{
                    document.querySelectorAll("[data-fs-pick]").forEach(el => el.removeAttribute("data-fs-pick"));
                    const panes = Array.from(document.querySelectorAll("[role='dialog'], .cdk-overlay-pane"))
                      .filter(el => el.getBoundingClientRect().width > 0);
                    const btns = [];
                    for (const p of panes) {{
                        for (const b of p.querySelectorAll("button[role='option']")) {{
                            if ((b.innerText || '').trim()) btns.push(b);
                        }}
                    }}
                    const target = btns[{matched_idx}];
                    if (!target) return false;
                    target.setAttribute("data-fs-pick", "1");
                    return true;
                }})()"""
            )
        )
        if not tagged:
            self._dismiss_overlays()
            raise FlowAutomationError(f"标记待选素材按钮失败：{label_substring}")

        self.t.click("[data-fs-pick='1']")
        time.sleep(0.55)
        # On wide split-pane layout, clicking an option previews it and requires clicking '添加到提示' / '设为起始帧' / 'Add to prompt'
        self.t.evaluate(
            """(() => {
                const pane = Array.from(document.querySelectorAll(".cdk-overlay-pane, [role='dialog']"))
                  .find(el => el.getBoundingClientRect().width > 0);
                if (!pane) return false;
                const confirmBtn = Array.from(pane.querySelectorAll("button"))
                  .find(b => b.getBoundingClientRect().width > 0 && /添加到提示|Add to prompt|起始帧|结束帧|确认|Confirm|使用此|Select/i.test(b.innerText || ''));
                if (confirmBtn) { confirmBtn.click(); return true; }
                return false;
            })()"""
        )
        time.sleep(0.55)
        self._dismiss_overlays()
        return True

    def _content_addressed_upload_copy(self, resolved: Path) -> Path:
        """Create/reuse a short content-hashed upload alias (<=27 chars) so rerolled local images never collide with stale Flow uploads."""
        import shutil
        import tempfile

        digest = hashlib.md5(resolved.read_bytes()).hexdigest()[:4]
        stem_prefix = resolved.stem[:18]
        alias_name = f"{stem_prefix}_{digest}{resolved.suffix.lower()}"
        cache_dir = Path(tempfile.gettempdir()) / "flow_studio_uploads"
        cache_dir.mkdir(parents=True, exist_ok=True)
        alias_path = cache_dir / alias_name
        if not alias_path.is_file() or alias_path.stat().st_size != resolved.stat().st_size:
            shutil.copy2(resolved, alias_path)
        return alias_path

    def attach_local_asset(self, asset_path: Path, *, slot: str = "ingredient") -> None:
        """Collision-safe attachment: use cached Flow label ONLY if unique in library, else upload content-hashed short filename."""
        resolved = asset_path.resolve()
        cached_label = self.generated_asset_labels.get(str(resolved))
        if cached_label:
            if self.attach_project_asset_by_label(cached_label, slot=slot, require_unique=True):
                return
            console.print(
                f"[dim]  素材标签 '{cached_label}' 存在重名或未就绪，自动改用内容哈希短名上传：{resolved.name}[/dim]"
            )
        upload_path = self._content_addressed_upload_copy(resolved)
        self.ensure_uploaded_to_project([upload_path], slot=slot)
        self.attach_project_asset_by_label(upload_path.name, slot=slot, require_unique=False)

    def _fill_and_submit_prompt(self, prompt: str) -> None:
        self._dismiss_overlays()
        clean_prompt = " ".join(prompt.split())
        self.t.type_text("div[role='textbox'][contenteditable='true']", clean_prompt, clear=True)
        time.sleep(0.45)
        # Trusted Enter key submits reliably (even when preview drawer is hidden and under reCAPTCHA)
        self.t.evaluate("document.querySelector(\"div[role='textbox'][contenteditable='true']\")?.focus(); true;")
        time.sleep(0.15)
        self.t.press("Enter")
        time.sleep(1.0)
        # Verify textbox cleared (submitted); if still non-empty, fall back to clicking submit_button
        remaining = int(
            self.t.evaluate(
                "(() => (document.querySelector(\"div[role='textbox'][contenteditable='true']\")?.innerText || '').trim().length)()"
            )
            or 0
        )
        if remaining > 0:
            self._click_first(self._cfg("composer", "submit_button"), label="submit_button")

    # ------------------------------------------------------------------
    # Media polling & browser-session download
    # ------------------------------------------------------------------
    def _list_canvas_media_urls(self, kind: str, *, exclude_uploaded_files: bool = False) -> list[str]:
        if kind == "video":
            js = """(() => Array.from(document.querySelectorAll('flow-grid-tile-container video, video'))
                .map(v => v.currentSrc || v.src || (v.querySelector('source') ? v.querySelector('source').src : ''))
                .filter(Boolean))()"""
        else:
            js = f"""(() => {{
                const skipUploads = {json.dumps(exclude_uploaded_files)};
                const tiles = Array.from(document.querySelectorAll('flow-grid-tile-container'));
                if (tiles.length > 0) {{
                    return tiles.map(t => {{
                        const aria = (t.getAttribute('aria-label') || '').trim();
                        const txt = (t.innerText || '').replace(/\\s+/g, ' ').trim();
                        if (/\\b\\d{{1,2}}%\\b/.test(txt) || /正在生成|未命名/.test(aria)) return '';
                        if (skipUploads && /\\.(png|jpe?g|webp)$/i.test(aria)) return '';
                        const img = t.querySelector('img');
                        if (!img || img.naturalWidth < 256) return '';
                        return img.currentSrc || img.src || '';
                    }}).filter(Boolean);
                }}
                return Array.from(document.querySelectorAll('img'))
                    .filter(i => i.naturalWidth >= 256 && i.alt !== '素材图片' && !i.src.includes('gstatic.com') && !i.src.includes('lh3.google.com/u/0/ogw'))
                    .map(i => i.currentSrc || i.src)
                    .filter(Boolean);
            }})()"""
        return list(self.t.evaluate(js) or [])

    def _check_error_toast(self) -> Optional[str]:
        keywords = self._cfg("results", "error_indicators")
        return self.t.evaluate(
            f"""(() => {{
                const kws = {json.dumps(keywords)};
                const candidates = Array.from(document.querySelectorAll("[role='alert'], .mat-mdc-snack-bar-label, [class*='toast'], [class*='error']"));
                for (const el of candidates) {{
                    const r = el.getBoundingClientRect();
                    if (r.width <= 0) continue;
                    const txt = (el.innerText || '').trim();
                    if (txt && kws.some(k => txt.toLowerCase().includes(k.toLowerCase()))) return txt;
                }}
                return null;
            }})()"""
        )

    @staticmethod
    def _media_url_key(url: str) -> str:
        """Normalize Google FIFE size suffixes (=s512-rw / =s1600-rw / =w512) so resized old tiles never look 'new'."""
        return re.sub(r"=(?:s|w|h)\d+[a-zA-Z0-9_-]*$", "", (url or "").strip())

    def _wait_for_new_media_url(self, kind: str, before_urls: set[str], label: str) -> str:
        deadline = time.time() + self.generation_timeout_sec
        start_ts = time.time()
        last_log = -10
        before_keys = {self._media_url_key(u) for u in before_urls}

        while time.time() < deadline:
            cur = self._list_canvas_media_urls(kind, exclude_uploaded_files=(kind == "image"))
            new_urls = [u for u in cur if self._media_url_key(u) not in before_keys]
            if new_urls:
                time.sleep(2.0)
                # Re-fetch in case final signed/high-res URL replaced a placeholder
                cur2 = self._list_canvas_media_urls(kind, exclude_uploaded_files=(kind == "image"))
                fresh = [u for u in cur2 if self._media_url_key(u) not in before_keys]
                return fresh[0] if fresh else new_urls[0]

            if err := self._check_error_toast():
                self._capture_debug(f"flow_err_{label}")
                raise FlowAutomationError(f"Google Flow 返回错误 ({label}): {err}")

            elapsed = int(time.time() - start_ts)
            if elapsed - last_log >= 10:
                console.print(f"[dim]  [{label}] 等待 Google Flow 生成中... ({elapsed}s / {self.generation_timeout_sec}s)[/dim]")
                last_log = elapsed
            time.sleep(5.0)

        self._capture_debug(f"timeout_{label}")
        raise TimeoutError(f"等待 Google Flow 生成 [{label}] 超时 (>{self.generation_timeout_sec}s)。")

    def _list_completed_video_tiles(self) -> list[dict[str, str]]:
        """Return finished video tiles on the 2026 Flow grid (rendered as thumbnail img + play_circle, not <video>)."""
        rows = self.t.evaluate(
            """(() => {
                const tiles = Array.from(document.querySelectorAll("flow-grid-tile-container"));
                return tiles.map(t => {
                    const aria = (t.getAttribute("aria-label") || "").trim();
                    const txt = (t.innerText || "").replace(/\\s+/g, " ").trim();
                    const img = t.querySelector("img");
                    const alt = img ? (img.getAttribute("alt") || "") : "";
                    const src = img ? (img.currentSrc || img.src || "") : "";
                    const isVideo = /视频|video/i.test(alt) || /play_circle/i.test(txt);
                    const inProgress = /\\b\\d{1,2}%\\b/.test(txt);
                    if (!isVideo || inProgress || !img || img.naturalWidth < 100) return null;
                    return { aria, src };
                }).filter(Boolean);
            })()"""
        )
        return list(rows or [])

    def _wait_for_new_video_tile(self, before_keys: set[str], label: str) -> dict[str, str]:
        deadline = time.time() + self.generation_timeout_sec
        start_ts = time.time()
        last_log = -10

        while time.time() < deadline:
            cur = self._list_completed_video_tiles()
            fresh = [row for row in cur if f"{row.get('aria')}||{row.get('src')}" not in before_keys]
            if fresh:
                time.sleep(2.0)
                return fresh[0]

            if err := self._check_error_toast():
                self._capture_debug(f"flow_err_{label}")
                raise FlowAutomationError(f"Google Flow 返回错误 ({label}): {err}")

            elapsed = int(time.time() - start_ts)
            if elapsed - last_log >= 10:
                console.print(f"[dim]  [{label}] 等待 Google Flow 视频生成中... ({elapsed}s / {self.generation_timeout_sec}s)[/dim]")
                last_log = elapsed
            time.sleep(3.0)

        self._capture_debug(f"timeout_{label}")
        raise TimeoutError(f"等待 Google Flow 生成 [{label}] 超时 (>{self.generation_timeout_sec}s)。")

    def _download_video_tile(self, tile_aria: str, output_path: Path, *, prefer_quality: str = "4k") -> Path:
        """Open a finished Flow video tile (/edit/...), download MP4 via native menu (supports 4K/1080p upscale), and return to grid."""
        opened = bool(
            self.t.evaluate(
                f"""(() => {{
                    const tiles = Array.from(document.querySelectorAll("flow-grid-tile-container"));
                    const target = tiles.find(t => (t.getAttribute("aria-label") || "").trim() === {json.dumps(tile_aria)}) || tiles[0];
                    if (!target) return false;
                    const img = target.querySelector("img") || target;
                    img.click();
                    return true;
                }})()"""
            )
        )
        if not opened:
            raise FlowAutomationError(f"未能打开已生成的视频卡片：{tile_aria}")

        # Wait for navigation into /edit/... detail page
        deadline = time.time() + 20.0
        while time.time() < deadline:
            if "/edit/" in self.t.url:
                break
            time.sleep(0.5)
        time.sleep(1.2)

        try:
            # Try requested quality first (e.g. 4K 已高清重塑 -> 1080p 已高清重塑 -> 720p 原始尺寸)
            order = ["4k", "1080p", "720p"] if prefer_quality.lower() == "4k" else (
                ["1080p", "720p"] if prefer_quality.lower() == "1080p" else ["720p"]
            )
            last_err: Optional[Exception] = None
            for q in order:
                try:
                    # Only close an open dropdown menu if present; avoid pressing Escape on /edit/ when idle
                    self.t.evaluate("document.querySelectorAll(\"[role='menu']\").length && document.body.click(); true;")
                    time.sleep(0.25)
                    self._click_first(self._cfg("results", "download_media_button"), label="download_media_button")
                    time.sleep(0.8)
                    q_regex = "/4k/i" if q == "4k" else ("/1080p/i" if q == "1080p" else "/720p|原始|Original/i")
                    trigger_js = f"""(() => {{
                        const items = Array.from(document.querySelectorAll("[role='menu'] button, [role='menuitem'], .cdk-overlay-pane button"))
                          .filter(el => el.getBoundingClientRect().width > 0);
                        const match = items.find(el => {q_regex}.test(el.innerText || ''));
                        if (!match) throw new Error('Quality option not found: {q}');
                        match.click();
                        return (match.innerText || '').trim();
                    }})()"""
                    dl_timeout = 720.0 if q == "4k" else (240.0 if q == "1080p" else 120.0)
                    console.print(f"[dim]  正在下载视频（画质档位：{q.upper()}，含云端高清重塑耗时）...[/dim]")
                    self.t.download_via_click(trigger_js, output_path, timeout_sec=dl_timeout)
                    last_err = None
                    break
                except Exception as exc:
                    last_err = exc
                    console.print(f"[yellow]  画质 {q.upper()} 下载未完成（{exc}），自动尝试下一档画质...[/yellow]")
            if last_err is not None:
                raise last_err
        finally:
            # Always navigate back to the project grid so subsequent shots can run cleanly
            self._dismiss_overlays()
            self._click_first(self._cfg("results", "back_to_project_button"), label="back_to_project_button", required=False)
            self._wait_for_textbox(timeout_sec=20.0)

        return output_path

    def _save_image_as_png(self, raw_bytes: bytes, output_path: Path) -> Path:
        """Convert Flow's WebP/JPEG response cleanly into a real PNG file for universal compatibility."""
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(BytesIO(raw_bytes)) as img:
            img.save(output_path, format="PNG")
        return output_path

    # ------------------------------------------------------------------
    # High-level generation operations
    # ------------------------------------------------------------------
    def generate_keyframe(
        self,
        *,
        shot_id: str,
        prompt: str,
        reference_images: list[Path],
        output_path: Path,
        image_model: str = "Nano Banana 2.1",
        thinking_level: str = "deep",
        aspect_ratio: str = "16:9",
        outputs: int = 1,
    ) -> Path:
        console.print(f"[cyan]▶ [{shot_id}] 生成关键帧 ({image_model} | {thinking_level} | {aspect_ratio} | x{outputs})...[/cyan]")
        last_err: Optional[Exception] = None
        for attempt in range(1, 3):
            try:
                self._recover_if_save_error()
                self.clear_composer()
                self.configure_flow_settings(
                    media_kind="image",
                    model=image_model,
                    aspect_ratio=aspect_ratio,
                    thinking_level=thinking_level,
                    outputs=outputs,
                )

                # Upload all missing reference Ingredients in ONE single batch (eliminates redundant modal dialog churn)
                valid_refs = [p.resolve() for p in reference_images if p.is_file()]
                if valid_refs:
                    batch_uploads = [
                        self._content_addressed_upload_copy(ref)
                        for ref in valid_refs
                        if not self.generated_asset_labels.get(str(ref))
                    ]
                    if batch_uploads:
                        self.ensure_uploaded_to_project(batch_uploads, slot="ingredient")
                        time.sleep(0.8)
                    for ref in valid_refs:
                        cached_label = self.generated_asset_labels.get(str(ref))
                        if cached_label and self.attach_project_asset_by_label(cached_label, slot="ingredient", require_unique=True):
                            time.sleep(0.6)
                            continue
                        alias = self._content_addressed_upload_copy(ref)
                        self.attach_project_asset_by_label(alias.name, slot="ingredient", require_unique=False)
                        time.sleep(0.6)

                # Snapshot canvas URLs cleanly WITHOUT extra dialog open/close spam
                before_urls = set(self._list_canvas_media_urls("image", exclude_uploaded_files=True))
                time.sleep(0.6)

                self._fill_and_submit_prompt(prompt)

                # Poll until a genuinely NEW (non-duplicate-hash) image completes
                rejected_urls: set[str] = set()
                deadline = time.time() + self.generation_timeout_sec
                saved_ok = False
                while time.time() < deadline:
                    if self._has_save_error_banner():
                        raise FlowAutomationError("Google Flow 报告「未能保存部分工作内容」，需刷新重试")
                    new_url = self._wait_for_new_media_url(
                        "image",
                        before_urls | rejected_urls,
                        f"{shot_id}_keyframe",
                    )
                    tmp_path = output_path.with_suffix(".raw")
                    # Upgrade Google FIFE thumbnail suffix (=s512-rw / =w512) to =s0 for full native resolution (e.g. 768x1376)
                    fullres_url = re.sub(r"=(?:s|w|h)\d+[a-zA-Z0-9_-]*$", "=s0", new_url)
                    try:
                        self.t.download_media_url(fullres_url, tmp_path)
                    except Exception:
                        self.t.download_media_url(new_url, tmp_path)
                    self._save_image_as_png(tmp_path.read_bytes(), output_path)
                    tmp_path.unlink(missing_ok=True)
                    img_md5 = hashlib.md5(output_path.read_bytes()).hexdigest()
                    if img_md5 in self.known_image_hashes:
                        console.print(
                            f"[yellow]  [{shot_id}] 拦截到重复旧图 (MD5={img_md5[:10]})，丢弃并继续等待真正的新生成图...[/yellow]"
                        )
                        output_path.unlink(missing_ok=True)
                        rejected_urls.add(new_url)
                        time.sleep(3.0)
                        continue
                    self.known_image_hashes.add(img_md5)
                    saved_ok = True
                    break

                if not saved_ok:
                    raise TimeoutError(f"等待 [{shot_id}] 非重复新关键帧超时。")

                # Read newly generated tile's aria-label directly from the canvas grid (zero extra modal dialog open/close!)
                found_label = self.t.evaluate(
                    """(() => {
                        const tiles = Array.from(document.querySelectorAll("flow-grid-tile-container"));
                        for (const t of tiles) {
                            const aria = (t.getAttribute("aria-label") || "").trim();
                            if (aria && !/\\.(png|jpe?g|webp)$/i.test(aria) && !/正在生成|未命名/.test(aria)) {
                                return aria;
                            }
                        }
                        return null;
                    })()"""
                )
                if found_label:
                    self.generated_asset_labels[str(output_path.resolve())] = str(found_label)
                    console.print(f"[dim]  已登记项目库关键帧标签：{found_label}[/dim]")

                console.print(f"[green]✓ [{shot_id}] 关键帧已保存：{output_path}[/green]")
                return output_path
            except Exception as exc:
                last_err = exc
                err_lo = str(exc).lower()
                # Never auto-reload or hammer retry on Flow verification/automation/policy/navigation interruptions
                if any(
                    k in err_lo
                    for k in ("自动化", "automated", "recaptcha", "验证", "verify", "政策", "policy", "点数", "credit", "navigation", "context was destroyed")
                ):
                    console.print(f"[red]  [{shot_id}] 检测到 Flow 提示或页面中断（{exc}），立即停止不强刷重试。[/red]")
                    raise
                if attempt < 2:
                    console.print(f"[yellow]  [{shot_id}] 第 {attempt} 次生成遇到异常（{exc}），等待 5s 后温和重试...[/yellow]")
                    time.sleep(5.0)
                    self._wait_for_textbox(timeout_sec=30.0)
                    continue
                raise
        assert last_err is not None
        raise last_err

    def generate_video(
        self,
        *,
        shot_id: str,
        mode: str,
        prompt: str,
        start_frame: Optional[Path],
        end_frame: Optional[Path],
        ingredients: list[Path],
        output_path: Path,
        video_model: str = "Omni 1.2 Flash",
        video_resolution: str = "720p",
        download_quality: str = "4k",
        aspect_ratio: str = "16:9",
        outputs: int = 1,
    ) -> Path:
        console.print(
            f"[cyan]▶ [{shot_id}] 生成视频 ({mode} | {video_model} | {video_resolution} -> 下载 {download_quality.upper()} | x{outputs})...[/cyan]"
        )
        self.clear_composer()

        submode = "frames" if mode == "frames_to_video" else "ingredients"
        self.configure_flow_settings(
            media_kind="video",
            video_input_mode=submode,
            model=video_model,
            aspect_ratio=aspect_ratio,
            resolution=video_resolution,
            outputs=outputs,
        )

        if mode == "frames_to_video":
            if start_frame and start_frame.is_file():
                self.attach_local_asset(start_frame, slot="start_frame")
            if end_frame and end_frame.is_file():
                self.attach_local_asset(end_frame, slot="end_frame")
        elif mode == "ingredients_to_video":
            valid_ing = [p.resolve() for p in ingredients if p.is_file()]
            if valid_ing:
                for ing in valid_ing:
                    self.attach_local_asset(ing, slot="ingredient")

        before_video_tiles = {
            f"{row.get('aria')}||{row.get('src')}" for row in self._list_completed_video_tiles()
        }
        self._fill_and_submit_prompt(prompt)
        new_tile = self._wait_for_new_video_tile(before_video_tiles, f"{shot_id}_video")
        console.print(f"[dim]  [{shot_id}] 检测到已生成视频：{new_tile.get('aria')}，正在下载 {download_quality.upper()} MP4...[/dim]")
        self._download_video_tile(str(new_tile.get("aria") or ""), output_path, prefer_quality=download_quality)
        console.print(f"[green]✓ [{shot_id}] 视频已保存：{output_path} ({output_path.stat().st_size / 1024 / 1024:.2f} MB)[/green]")
        return output_path
