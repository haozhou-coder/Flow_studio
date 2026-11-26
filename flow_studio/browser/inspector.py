from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml
from rich.console import Console
from rich.table import Table

from flow_studio.browser.transport import PageTransport

console = Console()

DOM_INVENTORY_JS = r"""
() => {
  const isVisible = (el) => {
    const rect = el.getBoundingClientRect();
    const style = window.getComputedStyle(el);
    return (
      rect.width > 0 &&
      rect.height > 0 &&
      style.visibility !== 'hidden' &&
      style.display !== 'none' &&
      parseFloat(style.opacity || '1') > 0.01
    );
  };

  const describe = (el) => {
    const rect = el.getBoundingClientRect();
    return {
      tag: el.tagName.toLowerCase(),
      role: el.getAttribute('role') || null,
      type: el.getAttribute('type') || null,
      id: el.id || null,
      name: el.getAttribute('name') || null,
      ariaLabel: el.getAttribute('aria-label') || null,
      placeholder: el.getAttribute('placeholder') || null,
      dataTestId: el.getAttribute('data-testid') || el.getAttribute('data-test-id') || null,
      contenteditable: el.getAttribute('contenteditable') || null,
      text: (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 140),
      classes: (typeof el.className === 'string' ? el.className : '').trim().slice(0, 140),
      visible: isVisible(el),
      rect: {
        x: Math.round(rect.x),
        y: Math.round(rect.y),
        w: Math.round(rect.width),
        h: Math.round(rect.height),
      },
    };
  };

  const queryAll = (sel) => Array.from(document.querySelectorAll(sel));

  return {
    url: location.href,
    title: document.title,
    viewport: { w: window.innerWidth, h: window.innerHeight },
    textInputs: queryAll("textarea, input[type='text'], [contenteditable='true'], [role='textbox']").map(describe),
    fileInputs: queryAll("input[type='file']").map(describe),
    buttons: queryAll("button, [role='button'], [role='combobox'], [role='tab'], a[href]").map(describe).filter(x => x.visible || x.ariaLabel || x.text),
    videos: queryAll("video").map(v => ({
      src: v.currentSrc || v.src || (v.querySelector('source') ? v.querySelector('source').src : null),
      poster: v.poster || null,
      rect: v.getBoundingClientRect().toJSON(),
      visible: isVisible(v),
    })),
    imagesCount: document.querySelectorAll("img").length,
  };
}
"""


def _probe_selector_js(transport: PageTransport, selector: str, *, allow_hidden: bool = False) -> tuple[int, str]:
    m_text_is = re.match(r"^(.*?):text-is\((['\"])(.*?)\2\)$", selector.strip())
    m_has_text = re.match(r"^(.*?):has-text\((['\"])(.*?)\2\)$", selector.strip())
    if m_text_is:
        base_css, needle, mode = (m_text_is.group(1).strip() or "*"), m_text_is.group(3), "exact"
    elif m_has_text:
        base_css, needle, mode = (m_has_text.group(1).strip() or "*"), m_has_text.group(3), "includes"
    else:
        base_css, needle, mode = selector.strip(), None, "css"

    res = transport.evaluate(
        f"""(() => {{
            try {{
                const els = Array.from(document.querySelectorAll({json.dumps(base_css)}));
                const mode = {json.dumps(mode)};
                const needle = {json.dumps(needle)};
                const allowHidden = {json.dumps(allow_hidden)};
                const matches = els.filter(el => {{
                    if (!allowHidden) {{
                        const r = el.getBoundingClientRect();
                        const s = getComputedStyle(el);
                        if (!(r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none')) return false;
                    }}
                    if (mode === 'css') return true;
                    const txt = (el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim();
                    return mode === 'exact' ? txt === needle : txt.toLowerCase().includes(needle.toLowerCase());
                }});
                const sample = matches[0] ? (matches[0].innerText || matches[0].textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 60) : '';
                return {{ count: matches.length, sample }};
            }} catch (e) {{
                return {{ count: 0, sample: '' }};
            }}
        }})()"""
    ) or {}
    return int(res.get("count", 0)), str(res.get("sample", ""))


def inspect_flow_page(
    transport: PageTransport,
    selectors_path: Path,
    output_dir: Path,
) -> dict[str, Any]:
    """Inspect live Google Flow DOM, test selector map, save JSON + screenshot, and render diagnostic table."""
    output_dir.mkdir(parents=True, exist_ok=True)
    selectors_cfg = yaml.safe_load(selectors_path.read_text(encoding="utf-8"))

    inventory = transport.evaluate(f"({DOM_INVENTORY_JS.strip()})()")
    screenshot_path = output_dir / "flow_dom_snapshot.png"
    snapshot_json_path = output_dir / "flow_dom_snapshot.json"

    saved_shot = transport.screenshot(screenshot_path)

    # Probe every configured selector group
    probe_report: dict[str, Any] = {}
    table = Table(title=f"Google Flow 页面元素校准报告 ({transport.url})", show_lines=True)
    table.add_column("模块.功能", style="cyan", no_wrap=True)
    table.add_column("状态", style="bold")
    table.add_column("命中的最佳选择器", style="green")
    table.add_column("匹配数量 / 示例文本")

    for section in ("login_check", "project", "composer", "results"):
        group = selectors_cfg.get(section, {})
        for key, cand_list in group.items():
            if not isinstance(cand_list, list):
                continue
            matched_sel = None
            matched_count = 0
            sample_text = ""
            for sel in cand_list:
                cnt, sample = _probe_selector_js(transport, sel, allow_hidden=(key == "file_input"))
                if cnt > 0:
                    matched_sel = sel
                    matched_count = cnt
                    sample_text = sample
                    break

            full_key = f"{section}.{key}"
            probe_report[full_key] = {
                "matched": matched_sel is not None,
                "selector": matched_sel,
                "count": matched_count,
                "sample": sample_text,
            }
            status_str = "[green]OK[/green]" if matched_sel else "[yellow]MISS[/yellow]"
            table.add_row(
                full_key,
                status_str,
                matched_sel or "-",
                f"{matched_count} | {sample_text}" if matched_sel else "当前页面未命中（可能在二级菜单或尚未进入项目）",
            )

    console.print(table)

    full_dump = {
        "captured_at": datetime.now().isoformat(timespec="seconds"),
        "screenshot": str(saved_shot) if saved_shot else None,
        "probe_report": probe_report,
        "inventory": inventory,
    }
    snapshot_json_path.write_text(json.dumps(full_dump, ensure_ascii=False, indent=2), encoding="utf-8")

    console.print(f"[cyan]已保存 DOM 诊断文件：{snapshot_json_path}[/cyan]")
    if saved_shot:
        console.print(f"[cyan]已保存当前页面截图：{saved_shot}[/cyan]")
    return full_dump
