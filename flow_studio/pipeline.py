from __future__ import annotations

import contextlib
import time
from pathlib import Path
from typing import Iterable, Iterator, Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from flow_studio.browser.cdp import CDPSession, is_cdp_ready
from flow_studio.browser.flow_driver import GoogleFlowDriver
from flow_studio.browser.transport import (
    PageTransport,
    PlaywrightTransport,
    T3PreviewTransport,
    is_t3_preview_available,
)
from flow_studio.media.composer import compose_episode, compute_editorial_cut_end
from flow_studio.media.ffmpeg_utils import extract_frame_at, extract_last_frame, probe_media
from flow_studio.media.qc import (
    ContinuityFinding,
    build_keyframe_contact_sheets,
    build_video_strip_sheets,
    validate_storyboard_continuity,
)
from flow_studio.models import (
    EpisodeRunState,
    EpisodeStoryboard,
    PostProductionConfig,
    SeriesConfig,
    ShotRunRecord,
    ShotSpec,
)
from flow_studio.script_gen import compile_keyframe_prompt, compile_plate_prompt, compile_video_prompt

console = Console()


def resolve_asset_path(base_dir: Path, raw_path: str) -> Path:
    p = Path(raw_path)
    if p.is_absolute():
        return p
    return (base_dir / p).resolve()


def resolve_scene_plate_path(
    series: SeriesConfig,
    series_dir: Path,
    shot: ShotSpec,
    state: Optional[EpisodeRunState] = None,
) -> Optional[Path]:
    """Return the clean empty establishing plate path for shot.scene + shot.scene_angle if available."""
    if not shot.scene or shot.scene not in series.scenes:
        return None
    scene = series.scenes[shot.scene]
    if not shot.scene_angle or shot.scene_angle not in scene.angles:
        return None
    angle = scene.angles[shot.scene_angle]
    if angle.image_path:
        p = resolve_asset_path(series_dir, angle.image_path)
        if p.is_file():
            return p
    if state is not None:
        key = f"{shot.scene}:{shot.scene_angle}"
        recorded = state.scene_plates.get(key)
        if recorded and Path(recorded).is_file():
            return Path(recorded)
    return None


def collect_shot_ingredients(
    series: SeriesConfig,
    series_dir: Path,
    shot: ShotSpec,
    ep_dir: Path,
    *,
    state: Optional[EpisodeRunState] = None,
    max_ingredients: int = 5,
) -> tuple[list[Path], bool, bool]:
    """Gather character Lookdev refs, empty scene plate, continuity anchors, extra refs, and style anchors.

    Priority budget (default 5 slots) tuned for Google Flow's Nano Banana 2.1:
      1) Primary Lookdev Hero Anchor per character (automatically prefers `face_reference_image`
         on `close_up` shots for macro facial/eye/lip precision, else `reference_images[0]`)
      2) Clean empty establishing plate (or scene ref fallback)
      3) Cross-shot visual continuity anchor keyframes (continuity_refs)
      4) Extra prop / pose ingredients
      5) Secondary character face/body Lookdev anchors & series-level cinematic `style_anchor_images`
    Returns: (ingredient_paths, has_empty_plate, has_continuity_ref)
    """
    seen: set[Path] = set()
    result: list[Path] = []
    has_empty_plate = False
    has_continuity_ref = False

    def _add(p: Path) -> bool:
        if len(result) >= max_ingredients:
            return False
        if p.is_file() and p not in seen:
            seen.add(p)
            result.append(p)
            return True
        return False

    # 1. Primary Lookdev Hero Anchor for every character in the shot
    secondary_char_refs: list[Path] = []
    for cid in shot.characters:
        if cid in series.characters:
            char = series.characters[cid]
            refs = [resolve_asset_path(series_dir, raw) for raw in char.reference_images]
            face_ref = resolve_asset_path(series_dir, char.face_reference_image) if char.face_reference_image else None
            if shot.shot_size == "close_up" and face_ref and face_ref.is_file():
                _add(face_ref)
                secondary_char_refs.extend(refs)
            else:
                if refs:
                    _add(refs[0])
                    if face_ref and face_ref.is_file():
                        secondary_char_refs.append(face_ref)
                    secondary_char_refs.extend(refs[1:])
                elif face_ref and face_ref.is_file():
                    _add(face_ref)

    # 2. Clean empty establishing plate (preferred over character-polluted scene_ref images)
    plate_path = resolve_scene_plate_path(series, series_dir, shot, state)
    if plate_path and _add(plate_path):
        has_empty_plate = True
    elif shot.scene and shot.scene in series.scenes:
        for raw in series.scenes[shot.scene].reference_images:
            _add(resolve_asset_path(series_dir, raw))

    # 3. Cross-shot visual continuity anchors (previous approved keyframes in same scene)
    if state is not None and shot.continuity_refs:
        for ref_shot_id in shot.continuity_refs:
            ref_rec = state.shots.get(ref_shot_id)
            if ref_rec and ref_rec.keyframe_path:
                if _add(Path(ref_rec.keyframe_path)):
                    has_continuity_ref = True

    # 4. Extra prop ingredients (reserve 1 final slot if shot.pose_ref is specified!)
    pose_path: Optional[Path] = None
    if shot.pose_ref:
        cand_ep = resolve_asset_path(ep_dir, shot.pose_ref)
        cand_series = resolve_asset_path(series_dir, shot.pose_ref)
        if cand_ep.is_file():
            pose_path = cand_ep
        elif cand_series.is_file():
            pose_path = cand_series

    effective_cap = max_ingredients - 1 if pose_path is not None else max_ingredients

    def _add_capped(p: Path) -> bool:
        if len(result) >= effective_cap:
            return False
        if p.is_file() and p not in seen:
            seen.add(p)
            result.append(p)
            return True
        return False

    for raw in shot.extra_ingredients:
        _add_capped(resolve_asset_path(ep_dir, raw))

    # 5. Secondary character face/body Lookdev refs & series-level cinematic style anchors
    for p in secondary_char_refs:
        _add_capped(p)
    for raw in series.visual_style.style_anchor_images:
        _add_capped(resolve_asset_path(series_dir, raw))

    # 6. Dedicated sanitized pose_ref ALWAYS pinned to the LAST ingredient slot
    if pose_path is not None and pose_path not in seen:
        if len(result) >= max_ingredients:
            result = result[: max_ingredients - 1]
        seen.add(pose_path)
        result.append(pose_path)

    return result, has_empty_plate, has_continuity_ref


def load_episode_context(episode_path: Path) -> tuple[EpisodeStoryboard, SeriesConfig, Path, Path]:
    ep_path = episode_path.resolve()
    ep = EpisodeStoryboard.from_yaml(ep_path)
    ep_dir = ep_path.parent
    series_path = resolve_asset_path(ep_dir, ep.series_config)
    series = SeriesConfig.from_yaml(series_path)
    return ep, series, ep_dir, series_path.parent


@contextlib.contextmanager
def open_flow_transport(
    *,
    backend: str = "auto",
    cdp_url: str = "http://127.0.0.1:9222",
    flow_url: str = "https://flow.google.com",
    tab_id: Optional[str] = None,
) -> Iterator[PageTransport]:
    """Open either Chrome CDP Playwright transport or T3 Code built-in browser transport."""
    chosen = backend
    if chosen == "auto":
        if is_cdp_ready(cdp_url):
            chosen = "cdp"
        elif is_t3_preview_available():
            chosen = "t3"
        else:
            chosen = "cdp"

    if chosen == "t3":
        console.print("[cyan]浏览器后端：T3 Code 内置预览浏览器[/cyan]")
        yield T3PreviewTransport(tab_id=tab_id, flow_url=flow_url)
        return

    console.print(f"[cyan]浏览器后端：本机 Chrome CDP ({cdp_url})[/cyan]")
    with CDPSession(cdp_url=cdp_url, flow_url=flow_url) as sess:
        assert sess.page is not None
        yield PlaywrightTransport(sess.page)


def audit_episode(episode_path: Path) -> list[ContinuityFinding]:
    """Run static pre-flight continuity linter and render a Rich audit report."""
    ep, series, ep_dir, series_dir = load_episode_context(episode_path)
    findings = validate_storyboard_continuity(series, ep, series_dir, ep_dir)

    table = Table(title=f"连续性预审报告：{ep.title} ({ep.episode_id})", show_lines=True)
    table.add_column("级别", no_wrap=True)
    table.add_column("镜头", style="cyan", no_wrap=True)
    table.add_column("代码", style="dim", no_wrap=True)
    table.add_column("说明")

    err_cnt = 0
    warn_cnt = 0
    for f in findings:
        if f.severity == "error":
            err_cnt += 1
            badge = "[bold red]ERROR[/bold red]"
        elif f.severity == "warning":
            warn_cnt += 1
            badge = "[bold yellow]WARN[/bold yellow]"
        else:
            badge = "[green]INFO[/green]"
        table.add_row(badge, f.shot_id, f.code, f.message)

    console.print(table)
    status = "[bold green]通过预审[/bold green]" if err_cnt == 0 else f"[bold red]阻断：{err_cnt} 个错误需先修复[/bold red]"
    console.print(
        Panel(
            f"状态：{status}  |  错误：[red]{err_cnt}[/red]  |  警告：[yellow]{warn_cnt}[/yellow]",
            title="防穿帮静态检查汇总",
            border_style="green" if err_cnt == 0 else "red",
        )
    )
    return findings


def generate_contact_sheets(
    episode_path: Path,
    *,
    output_root: Path,
    kind: str = "keyframes",
) -> list[Path]:
    """Generate labeled visual QC Contact Sheets for keyframes and/or video cut-point strips."""
    ep, _, _, _ = load_episode_context(episode_path)
    work_dir = output_root / ep.episode_id
    state_path = work_dir / "run_state.json"
    state = EpisodeRunState.load(state_path, ep.episode_id)
    qc_dir = work_dir / "qc"
    written: list[Path] = []
    if kind in ("keyframes", "both"):
        written.extend(build_keyframe_contact_sheets(ep, state, qc_dir))
    if kind in ("videos", "both"):
        written.extend(build_video_strip_sheets(ep, state, qc_dir))
    for p in written:
        console.print(f"[green]✓ 已生成审片巡检大图：{p}[/green]")
    return written


def plan_episode(episode_path: Path) -> None:
    """Validate storyboard, preview compiled prompts, and estimate Google Flow credit usage."""
    ep, series, ep_dir, series_dir = load_episode_context(episode_path)

    table = Table(title=f"分镜执行计划：{ep.title} ({ep.episode_id})", show_lines=True)
    table.add_column("#", style="cyan", no_wrap=True)
    table.add_column("幕/镜头", style="bold")
    table.add_column("机位/锚点/模式")
    table.add_column("参考图")
    table.add_column("台词（原生音频+字幕）")
    table.add_column("时长", justify="right")

    est_plates: set[str] = set()
    est_images = 0
    est_videos = 0
    est_credits = 0
    est_total_sec = 0.0

    for shot in ep.shots:
        ingredients, _, _ = collect_shot_ingredients(series, series_dir, shot, ep_dir)
        v_model = shot.video_model_override or series.flow_defaults.video_model
        i_model = shot.image_model_override or series.flow_defaults.image_model
        dl_q = shot.download_quality_override or series.flow_defaults.download_quality

        if shot.scene and shot.scene in series.scenes and shot.scene_angle:
            sc = series.scenes[shot.scene]
            if shot.scene_angle in sc.angles and not sc.angles[shot.scene_angle].image_path:
                est_plates.add(f"{shot.scene}:{shot.scene_angle}")

        needs_kf = (
            shot.generation_mode == "frames_to_video"
            and not shot.start_frame
            and not shot.chain_from_prev_last_frame
            and not shot.chain_from_shot
        )
        if needs_kf:
            est_images += 1
        if shot.end_keyframe_prompt and not shot.end_frame:
            est_images += 1
        if shot.generation_mode != "local_file" and not shot.local_video:
            est_videos += 1
            base_cost = 24 * series.flow_defaults.outputs_per_prompt
            upscale_cost = 50 if dl_q == "4k" else (20 if dl_q == "1080p" else 0)
            est_credits += base_cost + upscale_cost

        dur = shot.target_duration or (
            (shot.trim_end - shot.trim_start) / shot.speed if shot.trim_end else 4.0
        )
        est_total_sec += dur

        dlg_text = "\n".join(f"[{d.speaker}] {d.text}" for d in shot.dialogue) or "[dim](无台词/动作镜)[/dim]"
        mode_lines = [
            f"{shot.scene or '-'}:{shot.scene_angle or 'default'}",
            f"[dim]{v_model} ({series.flow_defaults.video_resolution}->{dl_q} x{series.flow_defaults.outputs_per_prompt})[/dim]",
        ]
        if needs_kf:
            mode_lines.append(f"[dim]+KF: {i_model}[/dim]")
        if shot.continuity_refs:
            mode_lines.append(f"[cyan]+锚点:{','.join(shot.continuity_refs)}[/cyan]")
        if shot.chain_from_prev_last_frame:
            mode_lines.append("[yellow]+精确切点尾帧链[/yellow]")
        elif shot.chain_from_shot:
            mode_lines.append(f"[yellow]+继承:{shot.chain_from_shot}[/yellow]")
        if shot.transition_in != "cut":
            mode_lines.append(f"[magenta]+转场:{shot.transition_in}[/magenta]")

        title_cell = f"{shot.act}\n{shot.title or shot.id}" if shot.act else (shot.title or shot.id)
        table.add_row(
            shot.id,
            title_cell,
            "\n".join(mode_lines),
            f"{len(ingredients)} 张",
            dlg_text,
            f"{dur:.1f}s",
        )

    console.print(table)
    console.print(
        Panel(
            f"总镜头数：[bold]{len(ep.shots)}[/bold]  |  "
            f"空景底图：[bold cyan]{len(est_plates)}[/bold cyan] (0点数)  |  "
            f"关键帧：[bold cyan]{est_images}[/bold cyan] (0点数)  |  "
            f"视频：[bold magenta]{est_videos}[/bold magenta] 次 (约 ~{est_credits} 点数)  |  "
            f"预计成片：[bold green]{est_total_sec:.1f}s[/bold green] (目标 {ep.target_duration_sec}s)\n"
            f"推荐零废片流程：`audit` 静态防穿帮预审 → `--stage plates` 拍空景 → `--stage keyframes` 全集出图 → `contact-sheet` 审片 → `--stage videos` 720p定剪 → 精选镜头升4K。",
            title="额度与时长预估（未消耗任何额度）",
            border_style="cyan",
        )
    )


def _archive_take_before_overwrite(path: Path) -> Optional[Path]:
    """Non-destructive Take versioning (absorbed from waoowaoo/KomaSlate): archive prior take into _takes/ before --force overwrite."""
    if not path.is_file():
        return None
    import shutil

    takes_dir = path.parent / "_takes"
    takes_dir.mkdir(parents=True, exist_ok=True)
    idx = 1
    while True:
        cand = takes_dir / f"{path.stem}_v{idx:02d}{path.suffix}"
        if not cand.exists():
            shutil.copy2(path, cand)
            console.print(f"[dim]  已无损归档旧 Take：{cand.name}[/dim]")
            return cand
        idx += 1


def _extract_chain_start_frame(
    source_shot: ShotSpec,
    source_video: Path,
    output_image: Path,
    chain_mode: str,
) -> Path:
    """Extract either the exact editorial cut frame (recommended) or raw tail frame for seamless shot chaining."""
    if chain_mode == "raw_end":
        return extract_last_frame(source_video, output_image)
    info = probe_media(source_video)
    cut_end = compute_editorial_cut_end(source_shot, info.duration)
    target_ts = max(0.0, cut_end - 0.04)
    return extract_frame_at(source_video, output_image, target_ts)


def run_episode_pipeline(
    episode_path: Path,
    *,
    output_root: Path,
    selectors_path: Path,
    stage: str = "all",
    only_shots: Optional[Iterable[str]] = None,
    force: bool = False,
    new_project: bool = False,
    backend: str = "auto",
    cdp_url_override: Optional[str] = None,
    tab_id: Optional[str] = None,
) -> Optional[Path]:
    """Execute empty scene plates, keyframes, video generation, and FFmpeg cinema composition with full resume support."""
    ep, series, ep_dir, series_dir = load_episode_context(episode_path)
    only_set = set(only_shots) if only_shots else None

    work_dir = output_root / ep.episode_id
    plates_dir = work_dir / "plates"
    kf_dir = work_dir / "keyframes"
    raw_dir = work_dir / "raw_videos"
    debug_dir = work_dir / "debug"
    state_path = work_dir / "run_state.json"

    for d in (plates_dir, kf_dir, raw_dir, debug_dir):
        d.mkdir(parents=True, exist_ok=True)

    state = EpisodeRunState.load(state_path, ep.episode_id)
    for shot in ep.shots:
        state.shots.setdefault(shot.id, ShotRunRecord(shot_id=shot.id))
    shot_map = {s.id: s for s in ep.shots}

    # Determine required empty scene plates for targeted shots (ViMax Camera Tree order: wide/master first per scene!)
    required_plates: list[tuple[str, str]] = []
    if stage in ("all", "plates"):
        seen_plate_keys: set[str] = set()
        raw_plates: list[tuple[str, str]] = []
        for s in ep.shots:
            if only_set is not None and s.id not in only_set:
                continue
            if s.scene and s.scene in series.scenes and s.scene_angle:
                sc = series.scenes[s.scene]
                if s.scene_angle in sc.angles:
                    key = f"{s.scene}:{s.scene_angle}"
                    if key not in seen_plate_keys:
                        seen_plate_keys.add(key)
                        raw_plates.append((s.scene, s.scene_angle))
        # Within each scene, generate wide/master establishing plate first so sub-angles inherit identical geometry
        scene_order: list[str] = []
        by_scene: dict[str, list[tuple[str, str]]] = {}
        for sc_id, ang_id in raw_plates:
            if sc_id not in by_scene:
                scene_order.append(sc_id)
                by_scene[sc_id] = []
            by_scene[sc_id].append((sc_id, ang_id))
        for sc_id in scene_order:
            group = by_scene[sc_id]
            group.sort(key=lambda pair: 0 if ("wide" in pair[1] or "master" in pair[1]) else 1)
            required_plates.extend(group)

    need_browser = (
        (stage in ("all", "plates") and bool(required_plates))
        or (
            stage in ("all", "keyframes", "videos")
            and any(
                (only_set is None or s.id in only_set)
                and s.generation_mode != "local_file"
                and not s.local_video
                for s in ep.shots
            )
        )
    )

    if need_browser:
        cdp_url = cdp_url_override or series.flow_defaults.cdp_url
        # Episode-isolated Flow project architecture: each episode owns its own clean Flow project unless pinned
        project_url = None if new_project else (ep.project_url or state.flow_project_url)

        with open_flow_transport(
            backend=backend,
            cdp_url=cdp_url,
            flow_url=series.flow_defaults.flow_url,
            tab_id=tab_id,
        ) as transport:
            driver = GoogleFlowDriver(
                transport,
                selectors_path,
                debug_dir=debug_dir,
                generation_timeout_sec=series.flow_defaults.generation_timeout_sec,
            )
            if new_project:
                # Navigate to Flow home so open_or_create_project creates a brand-new isolated project
                transport.goto(series.flow_defaults.flow_url)
                time.sleep(2.0)
            series_prefix = series.series_id.split("_")[0][:12] or "series"
            stage_tag = "kf" if stage in ("plates", "keyframes") else ("vid" if stage == "videos" else "ep")
            canonical_project_name = f"{series_prefix}_{ep.episode_id}_{stage_tag}"
            active_project_url = driver.open_or_create_project(project_url, project_name=canonical_project_name)
            if new_project or state.flow_project_url != active_project_url:
                # Clear stale asset labels from any prior Flow project so assets upload cleanly into this project
                for s_rec in state.shots.values():
                    s_rec.keyframe_asset_label = None
                    s_rec.end_keyframe_asset_label = None
            state.flow_project_url = active_project_url
            state.save(state_path)

            # Pre-seed known image hashes (for duplicate-tile rejection) & Flow labels from current project
            for plate_p in state.scene_plates.values():
                driver.register_known_image(Path(plate_p))
            for s_rec in state.shots.values():
                if s_rec.keyframe_path:
                    kp = Path(s_rec.keyframe_path)
                    driver.register_known_image(kp)
                    if s_rec.keyframe_asset_label:
                        driver.generated_asset_labels[str(kp.resolve())] = s_rec.keyframe_asset_label
                if s_rec.end_keyframe_path:
                    ekp = Path(s_rec.end_keyframe_path)
                    driver.register_known_image(ekp)
                    if s_rec.end_keyframe_asset_label:
                        driver.generated_asset_labels[str(ekp.resolve())] = s_rec.end_keyframe_asset_label

            # Stage 0: Character-free multi-angle empty establishing plates (0 credits!)
            if stage in ("all", "plates") and required_plates:
                import hashlib

                ep_short = ep.episode_id[:10]
                generated_plates_this_run: dict[str, Path] = {}
                for p_idx, (scene_id, angle_id) in enumerate(required_plates, start=1):
                    sc = series.scenes[scene_id]
                    ang = sc.angles[angle_id]
                    plate_key = f"{scene_id}:{angle_id}"
                    if ang.image_path:
                        existing_static = resolve_asset_path(series_dir, ang.image_path)
                        if existing_static.is_file():
                            state.scene_plates[plate_key] = str(existing_static)
                            continue
                    # Reuse already-tracked plate path if present; otherwise assign collision-safe short hash filename (<=22 chars)
                    tracked = Path(state.scene_plates[plate_key]) if plate_key in state.scene_plates else None
                    if tracked and tracked.is_file():
                        plate_out = tracked
                    else:
                        key_tag = hashlib.md5(plate_key.encode("utf-8")).hexdigest()[:4]
                        plate_out = plates_dir / f"{ep_short}_p_{key_tag}.png"
                    if not force and plate_out.is_file():
                        state.scene_plates[plate_key] = str(plate_out)
                        generated_plates_this_run.setdefault(scene_id, plate_out)
                        console.print(f"[dim]跳过已完成空景底图：{plate_key} ({plate_out.name})[/dim]")
                        continue

                    # Seed with already generated master plate of the same scene in this run (or non-forced state);
                    # if this is the first plate of a sub-room scene, seed with scene.reference_images (same-home palette/lighting plates!)
                    plate_refs: list[Path] = []
                    if scene_id in generated_plates_this_run and generated_plates_this_run[scene_id].is_file():
                        plate_refs.append(generated_plates_this_run[scene_id])
                    elif not force:
                        for prev_key, prev_path in state.scene_plates.items():
                            if prev_key != plate_key and prev_key.startswith(f"{scene_id}:") and Path(prev_path).is_file():
                                plate_refs.append(Path(prev_path))
                                break
                    if not plate_refs and sc.reference_images:
                        for raw_ref in sc.reference_images[:2]:
                            rp = resolve_asset_path(series_dir, raw_ref)
                            if rp.is_file():
                                plate_refs.append(rp)
                    plate_prompt = compile_plate_prompt(
                        series,
                        sc,
                        ang,
                        aspect_ratio=ep.aspect_ratio or series.flow_defaults.aspect_ratio,
                    )
                    if force and plate_out.is_file():
                        _archive_take_before_overwrite(plate_out)
                    driver.generate_keyframe(
                        shot_id=f"plate_{scene_id}_{angle_id}",
                        prompt=plate_prompt,
                        reference_images=plate_refs,
                        output_path=plate_out,
                        image_model=series.flow_defaults.image_model,
                        thinking_level=series.flow_defaults.image_thinking,
                        aspect_ratio=ep.aspect_ratio or series.flow_defaults.aspect_ratio,
                        outputs=1,
                    )
                    state.scene_plates[plate_key] = str(plate_out)
                    generated_plates_this_run.setdefault(scene_id, plate_out)
                    state.save(state_path)
                    time.sleep(series.flow_defaults.cooldown_sec)

            prev_shot_spec: Optional[ShotSpec] = None
            prev_video_path: Optional[Path] = None

            for shot in ep.shots:
                rec = state.shots[shot.id]
                if only_set is not None and shot.id not in only_set:
                    prev_shot_spec = shot
                    if rec.raw_video_path and Path(rec.raw_video_path).is_file():
                        prev_video_path = Path(rec.raw_video_path)
                    continue

                if shot.generation_mode == "local_file" or shot.local_video:
                    if shot.local_video:
                        local_p = resolve_asset_path(ep_dir, shot.local_video)
                        rec.raw_video_path = str(local_p)
                        rec.status = "video_done"
                        prev_shot_spec = shot
                        prev_video_path = local_p
                        state.save(state_path)
                    continue

                ingredients, has_empty_plate, has_cont_ref = collect_shot_ingredients(
                    series, series_dir, shot, ep_dir, state=state
                )
                image_model = shot.image_model_override or series.flow_defaults.image_model
                video_model = shot.video_model_override or series.flow_defaults.video_model
                video_res = series.flow_defaults.video_resolution
                dl_quality = shot.download_quality_override or series.flow_defaults.download_quality
                aspect = ep.aspect_ratio or series.flow_defaults.aspect_ratio

                # Stage A: Keyframe preparation (uniquely named per episode+shot to eliminate Flow asset collisions)
                start_frame_path: Optional[Path] = None
                end_frame_path: Optional[Path] = None

                if shot.start_frame:
                    start_frame_path = resolve_asset_path(ep_dir, shot.start_frame)
                elif shot.chain_from_prev_last_frame and prev_shot_spec is not None and prev_video_path and prev_video_path.is_file():
                    chained = kf_dir / f"{ep.episode_id[:10]}_{shot.id}_c.png"
                    _extract_chain_start_frame(prev_shot_spec, prev_video_path, chained, shot.chain_frame_mode)
                    start_frame_path = chained
                    rec.keyframe_path = str(chained)
                    rec.keyframe_asset_label = None
                    console.print(
                        f"[cyan]↳ [{shot.id}] 已按精确切点从上一镜 ({prev_shot_spec.id}) 提取尾帧：{chained.name}[/cyan]"
                    )
                elif shot.chain_from_shot and shot.chain_from_shot in state.shots:
                    src_rec = state.shots[shot.chain_from_shot]
                    src_spec = shot_map.get(shot.chain_from_shot)
                    if src_rec.raw_video_path and Path(src_rec.raw_video_path).is_file() and src_spec is not None:
                        chained = kf_dir / f"{ep.episode_id[:10]}_{shot.id}_f.png"
                        _extract_chain_start_frame(src_spec, Path(src_rec.raw_video_path), chained, shot.chain_frame_mode)
                        start_frame_path = chained
                        rec.keyframe_path = str(chained)
                        rec.keyframe_asset_label = None
                        console.print(f"[cyan]↳ [{shot.id}] 已从 {shot.chain_from_shot} 精确切点提取首帧：{chained.name}[/cyan]")
                    elif src_rec.keyframe_path and Path(src_rec.keyframe_path).is_file():
                        start_frame_path = Path(src_rec.keyframe_path)
                elif shot.chain_from_prev_last_frame and stage == "keyframes" and only_set is None:
                    console.print(f"[dim]跳过尾帧链镜头关键帧预生成（将在视频阶段精确截取上镜切点）：{shot.id}[/dim]")
                elif shot.generation_mode == "frames_to_video" and stage in ("all", "keyframes"):
                    # Reuse legacy s01_start.png if checkpointed, else use globally unique short filename (<=22 chars)
                    legacy_kf = Path(rec.keyframe_path) if rec.keyframe_path else None
                    kf_out = kf_dir / f"{ep.episode_id[:10]}_{shot.id}_s.png"
                    if not force and legacy_kf and legacy_kf.is_file():
                        start_frame_path = legacy_kf
                        console.print(f"[dim]跳过已完成关键帧：{shot.id}[/dim]")
                    elif not force and kf_out.is_file() and rec.keyframe_path:
                        start_frame_path = kf_out
                        console.print(f"[dim]跳过已完成关键帧：{shot.id}[/dim]")
                    else:
                        if force and kf_out.is_file():
                            _archive_take_before_overwrite(kf_out)
                        has_costume_ref = any("costumes" in p.parts for p in ingredients)
                        pose_idx: Optional[int] = None
                        resolved_pose_mode = shot.pose_mode
                        for idx_p, ing_p in enumerate(ingredients, start=1):
                            if "poses" in ing_p.parts or (shot.pose_ref and ing_p.name == Path(shot.pose_ref).name):
                                pose_idx = idx_p
                                if resolved_pose_mode == "auto":
                                    resolved_pose_mode = "depth" if ing_p.name.lower().startswith("depth_") else "blue_sketch"
                        has_pose_ref = pose_idx is not None
                        kf_prompt = compile_keyframe_prompt(
                            series,
                            shot,
                            is_end_frame=False,
                            has_continuity_ref=has_cont_ref,
                            has_empty_plate=has_empty_plate,
                            has_costume_ref=has_costume_ref,
                            has_pose_ref=has_pose_ref,
                            pose_image_index=pose_idx,
                            pose_mode=resolved_pose_mode,
                            aspect_ratio=aspect,
                        )
                        rec.compiled_keyframe_prompt = kf_prompt
                        start_frame_path = driver.generate_keyframe(
                            shot_id=shot.id,
                            prompt=kf_prompt,
                            reference_images=ingredients,
                            output_path=kf_out,
                            image_model=image_model,
                            thinking_level=series.flow_defaults.image_thinking,
                            aspect_ratio=aspect,
                            outputs=series.flow_defaults.outputs_per_prompt,
                        )
                        rec.keyframe_path = str(start_frame_path)
                        rec.keyframe_asset_label = driver.generated_asset_labels.get(str(start_frame_path.resolve()))
                        rec.status = "keyframe_done"
                        state.save(state_path)
                        time.sleep(series.flow_defaults.cooldown_sec)

                if shot.end_frame:
                    end_frame_path = resolve_asset_path(ep_dir, shot.end_frame)
                elif shot.end_keyframe_prompt and stage in ("all", "keyframes"):
                    ekf_out = kf_dir / f"{ep.episode_id}_{shot.id}_end.png"
                    if not force and ekf_out.is_file() and rec.end_keyframe_path:
                        end_frame_path = ekf_out
                    else:
                        # Attach this shot's start keyframe as continuity anchor for end keyframe!
                        end_refs = list(ingredients)
                        if start_frame_path and start_frame_path.is_file() and start_frame_path not in end_refs:
                            end_refs.append(start_frame_path)
                        ekf_prompt = compile_keyframe_prompt(
                            series,
                            shot,
                            is_end_frame=True,
                            has_continuity_ref=True,
                            has_empty_plate=has_empty_plate,
                            aspect_ratio=aspect,
                        )
                        end_frame_path = driver.generate_keyframe(
                            shot_id=f"{shot.id}_end",
                            prompt=ekf_prompt,
                            reference_images=end_refs,
                            output_path=ekf_out,
                            image_model=image_model,
                            thinking_level=series.flow_defaults.image_thinking,
                            aspect_ratio=aspect,
                            outputs=series.flow_defaults.outputs_per_prompt,
                        )
                        rec.end_keyframe_path = str(end_frame_path)
                        rec.end_keyframe_asset_label = driver.generated_asset_labels.get(str(end_frame_path.resolve()))
                        state.save(state_path)
                        time.sleep(series.flow_defaults.cooldown_sec)

                # Stage B: Video generation (Omni 1.2 Flash / Veo 3.1)
                if stage in ("all", "videos"):
                    vid_out = raw_dir / f"{shot.id}.mp4"
                    if not force and vid_out.is_file() and rec.status == "video_done":
                        console.print(f"[dim]跳过已完成视频：{shot.id}[/dim]")
                        prev_shot_spec = shot
                        prev_video_path = vid_out
                    else:
                        if start_frame_path is None and rec.keyframe_path and Path(rec.keyframe_path).is_file():
                            start_frame_path = Path(rec.keyframe_path)
                        if end_frame_path is None and rec.end_keyframe_path and Path(rec.end_keyframe_path).is_file():
                            end_frame_path = Path(rec.end_keyframe_path)

                        v_prompt = compile_video_prompt(series, shot)
                        rec.compiled_video_prompt = v_prompt
                        rec.attempts += 1
                        if force and vid_out.is_file():
                            _archive_take_before_overwrite(vid_out)
                        try:
                            driver.generate_video(
                                shot_id=shot.id,
                                mode=shot.generation_mode,
                                prompt=v_prompt,
                                start_frame=start_frame_path,
                                end_frame=end_frame_path,
                                ingredients=ingredients,
                                output_path=vid_out,
                                video_model=video_model,
                                video_resolution=video_res,
                                download_quality=dl_quality,
                                aspect_ratio=aspect,
                                outputs=series.flow_defaults.outputs_per_prompt,
                            )
                            rec.raw_video_path = str(vid_out)
                            rec.download_quality_used = dl_quality
                            rec.status = "video_done"
                            rec.error = None
                            prev_shot_spec = shot
                            prev_video_path = vid_out
                            state.save(state_path)
                            time.sleep(series.flow_defaults.cooldown_sec)
                        except Exception as exc:
                            rec.status = "failed"
                            rec.error = str(exc)
                            state.save(state_path)
                            raise
                else:
                    prev_shot_spec = shot
                    if rec.raw_video_path and Path(rec.raw_video_path).is_file():
                        prev_video_path = Path(rec.raw_video_path)

    # Stage C: FFmpeg cinema composition
    if stage in ("all", "compose"):
        post_data = series.post.model_dump()
        if ep.post_override:
            post_data.update(ep.post_override)
        post_cfg = PostProductionConfig.model_validate(post_data)

        bgm_path: Optional[Path] = None
        if ep.bgm_path:
            bgm_path = resolve_asset_path(ep_dir, ep.bgm_path)
        elif post_cfg.bgm_path:
            bgm_path = resolve_asset_path(series_dir, post_cfg.bgm_path)

        target_shots = [s for s in ep.shots if (only_set is None or s.id in only_set)]
        shots_and_sources: list[tuple[ShotSpec, Path]] = []
        missing: list[str] = []
        for shot in target_shots:
            src: Optional[Path] = None
            if shot.local_video:
                src = resolve_asset_path(ep_dir, shot.local_video)
            elif state.shots[shot.id].raw_video_path:
                src = Path(state.shots[shot.id].raw_video_path)
            else:
                default_raw = raw_dir / f"{shot.id}.mp4"
                if default_raw.is_file():
                    src = default_raw

            if src is None or not src.is_file():
                missing.append(shot.id)
            else:
                shots_and_sources.append((shot, src))

        if missing:
            raise FileNotFoundError(
                f"以下镜头缺少视频素材，无法合成成片：{missing}。请先运行生成步骤或为这些镜头配置 local_video。"
            )

        suffix = f"_{'_'.join(sorted(only_set))}" if only_set else "_final"
        final_mp4 = work_dir / f"{ep.episode_id}{suffix}.mp4"
        console.print("[cyan]▶ 正在使用 FFmpeg 合成电影感成片（电影黑边 + 转场防爆音 + 语音对齐字幕 + BGM侧链闪避）...[/cyan]")
        compose_episode(
            shots_and_sources=shots_and_sources,
            work_dir=work_dir / "post",
            output_mp4=final_mp4,
            post=post_cfg,
            bgm_override=bgm_path,
        )
        state.final_output_path = str(final_mp4)
        state.save(state_path)
        console.print(Panel(f"[bold green]成片已导出：[/bold green]{final_mp4}", border_style="green"))
        return final_mp4

    return None
