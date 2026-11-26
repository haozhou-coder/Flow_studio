from __future__ import annotations

import os
import subprocess
import time
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import httpx
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright
from rich.console import Console
from rich.panel import Panel

console = Console()

CHROME_CANDIDATES = [
    Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Google" / "Chrome" / "Application" / "chrome.exe",
    Path(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")) / "Google" / "Chrome" / "Application" / "chrome.exe",
    Path(os.environ.get("LOCALAPPDATA", "")) / "Google" / "Chrome" / "Application" / "chrome.exe",
]


def find_chrome_executable() -> Path:
    for p in CHROME_CANDIDATES:
        if p.is_file():
            return p
    raise FileNotFoundError("未找到 Google Chrome，请确认本机已安装 Chrome 浏览器。")


def is_cdp_ready(cdp_url: str = "http://127.0.0.1:9222", timeout: float = 1.5) -> bool:
    try:
        resp = httpx.get(f"{cdp_url.rstrip('/')}/json/version", timeout=timeout)
        return resp.status_code == 200 and "webSocketDebuggerUrl" in resp.text
    except Exception:
        return False


def launch_dedicated_chrome(
    *,
    port: int = 9222,
    profile_dir: Path = Path(r"D:\Flow\.chrome-profile"),
    start_url: str = "https://flow.google.com",
    wait_ready_sec: float = 15.0,
) -> str:
    """Launch a clean dedicated Chrome instance with remote debugging enabled for Playwright CDP."""
    cdp_url = f"http://127.0.0.1:{port}"
    if is_cdp_ready(cdp_url):
        console.print(f"[green]已检测到正在运行的 Chrome CDP 实例：{cdp_url}[/green]")
        return cdp_url

    chrome_exe = find_chrome_executable()
    profile_dir.mkdir(parents=True, exist_ok=True)

    args = [
        str(chrome_exe),
        f"--remote-debugging-port={port}",
        f"--user-data-dir={profile_dir}",
        "--no-first-run",
        "--no-default-browser-check",
        "--start-maximized",
        start_url,
    ]
    subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    deadline = time.time() + wait_ready_sec
    while time.time() < deadline:
        if is_cdp_ready(cdp_url):
            console.print(f"[green]已启动专用 Chrome（Profile: {profile_dir}，CDP: {cdp_url}）[/green]")
            return cdp_url
        time.sleep(0.5)

    raise RuntimeError(
        f"启动 Chrome 后在 {wait_ready_sec}s 内未监听到 CDP 端口 {port}。"
        "请确认该端口未被占用，或尝试先运行 launch_chrome.ps1。"
    )


class CDPSession:
    """Context manager that attaches Playwright to a running local Chrome via CDP without closing the user's browser."""

    def __init__(self, cdp_url: str = "http://127.0.0.1:9222", flow_url: str = "https://flow.google.com"):
        self.cdp_url = cdp_url.rstrip("/")
        self.flow_url = flow_url
        self._pw: Optional[Playwright] = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None

    def __enter__(self) -> "CDPSession":
        if not is_cdp_ready(self.cdp_url):
            parsed = urlparse(self.cdp_url)
            port = parsed.port or 9222
            raise RuntimeError(
                f"无法连接到 Chrome CDP ({self.cdp_url})。\n"
                f"请先运行 `python -m flow_studio chrome` 或 `powershell -File D:\\Flow\\launch_chrome.ps1` "
                f"打开专用 Chrome（端口 {port}）并登录 Google Flow。"
            )
        self._pw = sync_playwright().start()
        self.browser = self._pw.chromium.connect_over_cdp(self.cdp_url)
        if self.browser.contexts:
            self.context = self.browser.contexts[0]
        else:
            self.context = self.browser.new_context()
        self.page = self._find_or_open_flow_page()
        return self

    def _find_or_open_flow_page(self) -> Page:
        assert self.context is not None
        for p in self.context.pages:
            url = (p.url or "").lower()
            if "labs.google" in url and "flow" in url:
                p.bring_to_front()
                return p
            if "flow.google.com" in url:
                p.bring_to_front()
                return p
        page = self.context.new_page()
        page.goto(self.flow_url, wait_until="domcontentloaded", timeout=60000)
        return page

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        # Disconnect Playwright cleanly WITHOUT closing the user's Chrome window/session
        try:
            if self._pw is not None:
                self._pw.stop()
        except Exception:
            pass


def wait_for_manual_login_if_needed(
    page: Page,
    *,
    workspace_selectors: list[str],
    sign_in_selectors: list[str],
    timeout_sec: int = 300,
) -> None:
    """Pause gracefully if Google login or human verification is required; never bypasses auth or challenges."""

    def _any_visible(selectors: list[str]) -> bool:
        for sel in selectors:
            try:
                loc = page.locator(sel).first
                if loc.is_visible(timeout=400):
                    return True
            except Exception:
                continue
        return False

    if _any_visible(workspace_selectors):
        return

    url_lower = (page.url or "").lower()
    needs_auth = (
        "accounts.google.com" in url_lower
        or _any_visible(sign_in_selectors)
        or not _any_visible(workspace_selectors)
    )
    if not needs_auth:
        return

    console.print(
        Panel(
            "[bold yellow]请在弹出的 Chrome 窗口中手动完成 Google 账号登录 / 人机验证，并进入 Google Flow 工作区。[/bold yellow]\n"
            f"当前页面：{page.url}\n"
            f"脚本将自动等待（最长 {timeout_sec} 秒），检测到 Flow 工作区就绪后立即继续...",
            title="等待手动登录 Google Flow",
            border_style="yellow",
        )
    )

    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        if "accounts.google.com" not in (page.url or "").lower() and _any_visible(workspace_selectors):
            console.print("[green]已检测到 Google Flow 工作区就绪！[/green]")
            return
        time.sleep(2.0)

    raise TimeoutError("等待登录 Google Flow 超时。请确认已在专用 Chrome 中登录并打开 Flow 页面后重试。")
