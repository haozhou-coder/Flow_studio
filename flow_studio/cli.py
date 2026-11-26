from __future__ import annotations

from pathlib import Path
from typing import Optional

import click
from rich.console import Console
from rich.table import Table

from flow_studio.browser.cdp import launch_dedicated_chrome
from flow_studio.browser.inspector import inspect_flow_page
from flow_studio.media.composer import export_vertical_short
from flow_studio.media.ffmpeg_utils import detect_crop_box, extract_reference_frames, probe_media
from flow_studio.media.pose import sanitize_charadb_pose
from flow_studio.media.qc import audit_video_audio
from flow_studio.pipeline import (
    audit_episode,
    generate_contact_sheets,
    open_flow_transport,
    plan_episode,
    run_episode_pipeline,
)
from flow_studio.script_gen import generate_episode_storyboard

console = Console()
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SELECTORS = PROJECT_ROOT / "config" / "flow_selectors.yaml"
DEFAULT_OUTPUT = PROJECT_ROOT / "output"


@click.group()
def main() -> None:
    """Flow Studio - Google Flow 自媒体 AI 动画全流程自动化工具"""


@main.command()
@click.argument("video_path", type=click.Path(exists=True, path_type=Path))
def probe(video_path: Path) -> None:
    """分析参考视频的分辨率、帧率、时长与电影黑边参数"""
    info = probe_media(video_path)
    crop = detect_crop_box(video_path)

    table = Table(title=f"视频参数分析：{video_path.name}")
    table.add_column("项目", style="cyan")
    table.add_column("数值", style="bold")
    table.add_row("分辨率", f"{info.width} x {info.height}")
    table.add_row("帧率 (FPS)", f"{info.fps}")
    table.add_row("时长", f"{info.duration:.2f} s")
    table.add_row("视频编码", info.video_codec)
    table.add_row("音频流", f"{info.audio_codec}" if info.has_audio else "无音频")
    table.add_row("有效画面裁剪框 (cropdetect)", crop or "未检测到明显黑边")
    if crop:
        w, h, _, _ = [int(x) for x in crop.split(":")]
        table.add_row("有效画幅比", f"{w / max(1, h):.2f}:1")
    console.print(table)


@main.command("extract-refs")
@click.argument("video_path", type=click.Path(exists=True, path_type=Path))
@click.option("-o", "--output-dir", type=click.Path(path_type=Path), required=True, help="参考图输出目录")
@click.option("-n", "--count", default=8, show_default=True, help="均匀抽帧数量（指定 --timestamps 时忽略）")
@click.option("-t", "--timestamps", default="", help="指定抽帧时间点（秒，逗号分隔，如 1.2,4.5,10.0）")
@click.option("--no-crop", is_flag=True, help="保留原始黑边，不自动裁切")
def extract_refs_cmd(video_path: Path, output_dir: Path, count: int, timestamps: str, no_crop: bool) -> None:
    """从参考视频自动抽帧（并去黑边），快速制作 Google Flow 角色/场景参考素材 (Ingredients)"""
    ts_list = [float(x.strip()) for x in timestamps.split(",") if x.strip()] if timestamps else None
    files = extract_reference_frames(
        video_path,
        output_dir,
        timestamps=ts_list,
        count=count,
        crop_letterbox=not no_crop,
    )
    console.print(f"[green]已提取 {len(files)} 张参考帧至：{output_dir}[/green]")
    for f in files:
        console.print(f"  - {f.name}")


@main.command()
@click.option("--port", default=9222, show_default=True, help="Chrome CDP 调试端口")
@click.option("--profile-dir", type=click.Path(path_type=Path), default=PROJECT_ROOT / ".chrome-profile", show_default=True)
@click.option("--url", default="https://flow.google.com", show_default=True)
def chrome(port: int, profile_dir: Path, url: str) -> None:
    """启动独立专用 Chrome（开启 CDP 调试端口）供登录 Google Flow"""
    cdp_url = launch_dedicated_chrome(port=port, profile_dir=profile_dir, start_url=url)
    console.print(
        f"[yellow]请在弹出的 Chrome 窗口中登录你的 Google 账号并打开一个 Flow 项目，然后运行：[/yellow]\n"
        f"  python -m flow_studio calibrate --cdp-url {cdp_url}"
    )


@main.command()
@click.option("--backend", type=click.Choice(["auto", "t3", "cdp"]), default="auto", show_default=True)
@click.option("--tab-id", default=None, help="指定 T3 内置浏览器标签页 ID")
@click.option("--cdp-url", default="http://127.0.0.1:9222", show_default=True)
@click.option("--selectors", type=click.Path(exists=True, path_type=Path), default=DEFAULT_SELECTORS, show_default=True)
@click.option("--output-dir", type=click.Path(path_type=Path), default=DEFAULT_OUTPUT, show_default=True)
def calibrate(backend: str, tab_id: Optional[str], cdp_url: str, selectors: Path, output_dir: Path) -> None:
    """连接已登录的浏览器（支持 T3 内置浏览器或本机 Chrome CDP），探测 Google Flow 页面元素并输出校准报告"""
    with open_flow_transport(backend=backend, cdp_url=cdp_url, tab_id=tab_id) as transport:
        inspect_flow_page(transport, selectors, output_dir)


@main.command()
@click.option("--series", "series_path", type=click.Path(exists=True, path_type=Path), required=True, help="series.yaml 路径")
@click.option("--episode-id", required=True, help="集数 ID，如 ep01_campus")
@click.option("--premise", required=True, help="本集剧情主题与核心设定")
@click.option("--duration", default=120, show_default=True, help="目标成片时长（秒）")
@click.option("--shots", default=26, show_default=True, help="目标镜头数")
@click.option("--env-file", type=click.Path(path_type=Path), default=PROJECT_ROOT / ".env", show_default=True)
@click.option("-o", "--output", type=click.Path(path_type=Path), required=True, help="输出分镜 YAML 路径")
def script(
    series_path: Path,
    episode_id: str,
    premise: str,
    duration: int,
    shots: int,
    env_file: Path,
    output: Path,
) -> None:
    """调用可选 LLM API（Gemini / OpenAI 兼容）一键生成标准 120s 连续分镜剧本 YAML"""
    ep = generate_episode_storyboard(
        series_path,
        episode_id=episode_id,
        premise=premise,
        target_duration_sec=duration,
        shot_count=shots,
        env_file=env_file if env_file.exists() else None,
        output_path=output,
    )
    console.print(f"[green]✓ 已生成分镜剧本：{output}（共 {len(ep.shots)} 个镜头）[/green]")
    plan_episode(output)


@main.command()
@click.argument("episode_path", type=click.Path(exists=True, path_type=Path))
def plan(episode_path: Path) -> None:
    """校验分镜剧本、预览完整英文 Prompt 与额度预估（不消耗额度）"""
    plan_episode(episode_path)


@main.command()
@click.argument("episode_path", type=click.Path(exists=True, path_type=Path))
def audit(episode_path: Path) -> None:
    """运行防穿帮连续性静态预审（180°轴线、锚点链、台词时长与资产完整性）"""
    findings = audit_episode(episode_path)
    if any(f.severity == "error" for f in findings):
        raise SystemExit(1)


@main.command("contact-sheet")
@click.argument("episode_path", type=click.Path(exists=True, path_type=Path))
@click.option(
    "--kind",
    type=click.Choice(["keyframes", "videos", "both"]),
    default="keyframes",
    show_default=True,
    help="生成关键帧连续性巡检表（keyframes）或视频首/中/切点尾帧表（videos）",
)
@click.option("--output-root", type=click.Path(path_type=Path), default=DEFAULT_OUTPUT, show_default=True)
def contact_sheet_cmd(episode_path: Path, kind: str, output_root: Path) -> None:
    """将已生成的空景/关键帧或视频首中尾帧拼接成带标注的导演审片巡检大图"""
    written = generate_contact_sheets(episode_path, output_root=output_root, kind=kind)
    if not written:
        console.print("[yellow]暂未找到可拼接的关键帧或视频素材。[/yellow]")


@main.command()
@click.argument("episode_path", type=click.Path(exists=True, path_type=Path))
@click.option(
    "--stage",
    type=click.Choice(["all", "plates", "keyframes", "videos", "compose"]),
    default="all",
    show_default=True,
    help="执行阶段：plates(空景底图) / keyframes(关键帧) / videos(出视频) / compose(后期合成) / all(全流程)",
)
@click.option("--only", default="", help="仅重跑指定镜头 ID（逗号分隔，如 s03,s05）")
@click.option("--force", is_flag=True, help="强制覆盖重新生成已有素材")
@click.option("--new-project", is_flag=True, help="强制为本集新建独立干净的 Google Flow 项目（避免旧项目资产膨胀）")
@click.option(
    "--backend",
    type=click.Choice(["auto", "t3", "cdp"]),
    default="auto",
    show_default=True,
    help="浏览器驱动后端：auto(自动优先检测) / t3(T3内置浏览器) / cdp(本机独立Chrome)",
)
@click.option("--tab-id", default=None, help="指定 T3 内置浏览器标签页 ID（留空自动查找 flow.google.com）")
@click.option("--cdp-url", default=None, help="覆盖 series.yaml 中的 Chrome CDP 地址")
@click.option("--selectors", type=click.Path(exists=True, path_type=Path), default=DEFAULT_SELECTORS, show_default=True)
@click.option("--output-root", type=click.Path(path_type=Path), default=DEFAULT_OUTPUT, show_default=True)
def run(
    episode_path: Path,
    stage: str,
    only: str,
    force: bool,
    new_project: bool,
    backend: str,
    tab_id: Optional[str],
    cdp_url: Optional[str],
    selectors: Path,
    output_root: Path,
) -> None:
    """执行自媒体视频自动化生产流程（支持断点续跑）"""
    only_list = [x.strip() for x in only.split(",") if x.strip()] or None
    run_episode_pipeline(
        episode_path,
        output_root=output_root,
        selectors_path=selectors,
        stage=stage,
        only_shots=only_list,
        force=force,
        new_project=new_project,
        backend=backend,
        cdp_url_override=cdp_url,
        tab_id=tab_id,
    )


@main.command("export-vertical")
@click.argument("source_mp4", type=click.Path(exists=True, path_type=Path))
@click.option("-o", "--output", type=click.Path(path_type=Path), required=True, help="输出 9:16 竖版短视频路径")
@click.option("--ass", "ass_path", type=click.Path(exists=True, path_type=Path), default=None, help="可选独立 ASS 字幕路径")
@click.option("--crf", default=16, show_default=True, help="x264 画面质量 CRF（越小越清晰）")
def export_vertical_cmd(source_mp4: Path, output: Path, ass_path: Optional[Path], crf: int) -> None:
    """将 16:9 电影母版导出为 1080x1920 9:16 抖音/TikTok 竖版短视频（居中电影构图 + 氛围虚化底）"""
    out = export_vertical_short(source_mp4, output, subtitle_ass_path=ass_path, crf=crf)
    console.print(f"[green]✓ 已导出 9:16 竖版成片：{out}[/green]")


@main.command("sanitize-pose")
@click.argument("input_image", type=click.Path(exists=True, path_type=Path))
@click.option("-o", "--output", type=click.Path(path_type=Path), required=True, help="净化后输出路径（推荐位于 sanitized/）")
@click.option("--mode", type=click.Choice(["blue_sketch", "silhouette"]), default="blue_sketch", show_default=True)
@click.option("--crop-ui", is_flag=True, help="若为页面卡片截图，自动裁掉顶/底 UI 栏")
@click.option("--keep-head", is_flag=True, help="不柔化头部五官线稿（默认柔化防脸型污染）")
def sanitize_pose_cmd(input_image: Path, output: Path, mode: str, crop_ui: bool, keep_head: bool) -> None:
    """将 charadb [線画] 姿态原图脱壳净化为暗冷灰非打印蓝线草图/剪影（零画风与角色污染）"""
    out = sanitize_charadb_pose(
        input_image,
        output,
        mode=mode,  # type: ignore[arg-type]
        crop_ui=crop_ui,
        blank_head=not keep_head,
    )
    console.print(f"[green]✓ 已生成净化姿势引导图：{out}[/green]")


@main.command("probe-audio")
@click.argument("video_path", type=click.Path(exists=True, path_type=Path))
@click.option("--no-dialogue", is_flag=True, help="声明本镜无台词（开启非法原生 BGM 泄露预警）")
def probe_audio_cmd(video_path: Path, no_dialogue: bool) -> None:
    """Phase 5/6 轻量音频探针：检测静音、对白截断风险与非法原生 BGM 泄露"""
    import json

    report = audit_video_audio(video_path, has_dialogue=not no_dialogue)
    console.print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
