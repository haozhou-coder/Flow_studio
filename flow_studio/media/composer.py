from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from flow_studio.media.ffmpeg_utils import detect_speech_window, probe_media, run_ffmpeg
from flow_studio.media.subtitles import (
    build_subtitle_events,
    ffmpeg_escape_filter_path,
    write_ass_file,
    write_srt_file,
)
from flow_studio.models import PostProductionConfig, ShotSpec


@dataclass
class PreparedClip:
    shot: ShotSpec
    path: Path
    duration: float
    speech_window: Optional[tuple[float, float]] = None


def _build_atempo_chain(speed: float) -> str:
    """FFmpeg atempo supports 0.5..2.0 per filter; chain filters for wider ranges."""
    parts: list[str] = []
    remaining = speed
    while remaining > 2.0:
        parts.append("atempo=2.0")
        remaining /= 2.0
    while remaining < 0.5:
        parts.append("atempo=0.5")
        remaining /= 0.5
    parts.append(f"atempo={remaining:.4f}")
    return ",".join(parts)


def compute_editorial_cut_end(shot: ShotSpec, source_duration: float) -> float:
    """Return the exact editorial end timestamp (seconds in raw source video) for a shot."""
    trim_start = min(shot.trim_start, max(0.0, source_duration - 0.1))
    if shot.trim_end is not None:
        return min(shot.trim_end, source_duration)
    if shot.target_duration is not None:
        return min(trim_start + shot.target_duration * shot.speed, source_duration)
    return source_duration


def prepare_shot_clip(
    shot: ShotSpec,
    source_video: Path,
    output_clip: Path,
    post: PostProductionConfig,
    *,
    fade_out_black_sec: float = 0.0,
) -> PreparedClip:
    """Trim, speed-adjust, normalize resolution/fps/audio, apply edge anti-pop fades & cinema bars."""
    info = probe_media(source_video)
    trim_start = min(shot.trim_start, max(0.0, info.duration - 0.1))
    trim_end = compute_editorial_cut_end(shot, info.duration)

    clip_span = max(0.15, trim_end - trim_start)
    expected_dur = clip_span / shot.speed

    # Video filtergraph: normalize to exact target resolution + fps + optional scene fades + cinema bars
    vf_parts = [
        f"scale={post.width}:{post.height}:force_original_aspect_ratio=increase",
        f"crop={post.width}:{post.height}",
        f"fps={post.fps}",
        "setsar=1",
    ]
    if abs(shot.speed - 1.0) > 1e-3:
        vf_parts.append(f"setpts=PTS/{shot.speed:.4f}")

    if shot.transition_in == "fade_black" and shot.transition_duration > 0:
        fade_in_d = min(shot.transition_duration, max(0.1, expected_dur * 0.35))
        vf_parts.append(f"fade=t=in:st=0:d={fade_in_d:.3f}")
    if fade_out_black_sec > 0:
        fade_out_d = min(fade_out_black_sec, max(0.1, expected_dur * 0.35))
        fade_out_st = max(0.0, expected_dur - fade_out_d)
        vf_parts.append(f"fade=t=out:st={fade_out_st:.3f}:d={fade_out_d:.3f}")

    if post.cinema_bars:
        active_h = int(round(post.width / post.cinema_aspect))
        active_h = active_h - (active_h % 2)
        bar_h = max(0, (post.height - active_h) // 2)
        if bar_h > 0:
            vf_parts.append(f"drawbox=x=0:y=0:w=iw:h={bar_h}:color=black:t=fill")
            vf_parts.append(f"drawbox=x=0:y=ih-{bar_h}:w=iw:h={bar_h}:color=black:t=fill")

    output_clip.parent.mkdir(parents=True, exist_ok=True)
    edge_fade = max(0.01, min(post.audio_edge_fade_sec, expected_dur * 0.2))

    # Build audio input/filter: always produce a clean 48kHz stereo track with both IN & OUT micro-fades
    if shot.mute_native_audio or not info.has_audio:
        cmd = [
            "-ss",
            f"{trim_start:.3f}",
            "-t",
            f"{clip_span:.3f}",
            "-i",
            str(source_video),
            "-f",
            "lavfi",
            "-t",
            f"{expected_dur:.3f}",
            "-i",
            "anullsrc=channel_layout=stereo:sample_rate=48000",
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-vf",
            ",".join(vf_parts),
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "16",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-shortest",
            str(output_clip),
        ]
    else:
        af_parts = ["aresample=48000", "aformat=channel_layouts=stereo"]
        if abs(shot.speed - 1.0) > 1e-3:
            af_parts.append(_build_atempo_chain(shot.speed))
        if abs(shot.audio_gain_db) > 1e-2:
            af_parts.append(f"volume={shot.audio_gain_db:+.1f}dB")

        a_in = max(edge_fade, shot.transition_duration * 0.5) if shot.transition_in == "fade_black" else edge_fade
        a_out = max(edge_fade, fade_out_black_sec * 0.5) if fade_out_black_sec > 0 else edge_fade
        a_out_st = max(0.0, expected_dur - a_out)
        af_parts.append(f"afade=t=in:st=0:d={a_in:.3f}")
        af_parts.append(f"afade=t=out:st={a_out_st:.3f}:d={a_out:.3f}")

        cmd = [
            "-ss",
            f"{trim_start:.3f}",
            "-t",
            f"{clip_span:.3f}",
            "-i",
            str(source_video),
            "-vf",
            ",".join(vf_parts),
            "-af",
            ",".join(af_parts),
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "16",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(output_clip),
        ]

    run_ffmpeg(cmd)
    out_info = probe_media(output_clip)
    speech_win: Optional[tuple[float, float]] = None
    if post.auto_align_subtitles and shot.dialogue and not shot.mute_native_audio:
        speech_win = detect_speech_window(output_clip)
    return PreparedClip(shot=shot, path=output_clip, duration=out_info.duration, speech_window=speech_win)


def _concat_with_dissolves(prepared: list[PreparedClip], output_mp4: Path, post: PostProductionConfig) -> list[float]:
    """Assemble clips supporting per-shot dissolve transitions and micro audio crossfades; returns per-shot overlaps."""
    overlaps = [0.0] * len(prepared)
    if len(prepared) == 1:
        return overlaps

    has_any_dissolve = any(
        c.shot.transition_in == "dissolve" and c.shot.transition_duration > 0.02
        for c in prepared[1:]
    )

    if not has_any_dissolve:
        list_file = output_mp4.parent / "concat_list.txt"
        lines = [f"file '{c.path.resolve().as_posix()}'" for c in prepared]
        list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        run_ffmpeg(
            [
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(list_file),
                "-c",
                "copy",
                str(output_mp4),
            ]
        )
        return overlaps

    # Build xfade + acrossfade filtergraph with normalized timebases so mixed cut/dissolve never fails
    inputs: list[str] = []
    for c in prepared:
        inputs.extend(["-i", str(c.path)])

    filter_parts: list[str] = []
    for idx in range(len(prepared)):
        filter_parts.append(
            f"[{idx}:v]fps={post.fps},settb=AVTB,format=yuv420p,setpts=PTS-STARTPTS[vin{idx}]"
        )
        filter_parts.append(
            f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[ain{idx}]"
        )

    cur_v = "[vin0]"
    cur_a = "[ain0]"
    timeline_len = prepared[0].duration

    for idx in range(1, len(prepared)):
        c = prepared[idx]
        d = (
            min(c.shot.transition_duration, max(0.05, min(timeline_len, c.duration) * 0.4))
            if c.shot.transition_in == "dissolve"
            else 0.0
        )
        out_v = f"[v{idx}]"
        out_a = f"[a{idx}]"
        if d > 0.02:
            offset = max(0.0, timeline_len - d)
            filter_parts.append(
                f"{cur_v}[vin{idx}]xfade=transition=fade:duration={d:.3f}:offset={offset:.3f},settb=AVTB{out_v}"
            )
            filter_parts.append(f"{cur_a}[ain{idx}]acrossfade=d={d:.3f}:c1=tri:c2=tri{out_a}")
            overlaps[idx] = d
            timeline_len = timeline_len + c.duration - d
        else:
            filter_parts.append(f"{cur_v}[vin{idx}]concat=n=2:v=1:a=0,settb=AVTB{out_v}")
            filter_parts.append(f"{cur_a}[ain{idx}]concat=n=2:v=0:a=1{out_a}")
            timeline_len = timeline_len + c.duration
        cur_v, cur_a = out_v, out_a

    run_ffmpeg(
        [
            *inputs,
            "-filter_complex",
            ";".join(filter_parts),
            "-map",
            cur_v,
            "-map",
            cur_a,
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "16",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(output_mp4),
        ]
    )
    return overlaps


def compose_episode(
    shots_and_sources: list[tuple[ShotSpec, Path]],
    work_dir: Path,
    output_mp4: Path,
    post: PostProductionConfig,
    *,
    bgm_override: Optional[Path] = None,
) -> Path:
    """Assemble trimmed clips into a continuous 120s anime drama with transitions, BGM ducking & aligned subtitles."""
    if not shots_and_sources:
        raise ValueError("没有可合成的视频镜头。")

    prep_dir = work_dir / "prepared_clips"
    prep_dir.mkdir(parents=True, exist_ok=True)

    prepared: list[PreparedClip] = []
    total_shots = len(shots_and_sources)
    for idx, (shot, src) in enumerate(shots_and_sources):
        next_shot = shots_and_sources[idx + 1][0] if idx + 1 < total_shots else None
        fade_out_black = (
            next_shot.transition_duration
            if (next_shot is not None and next_shot.transition_in == "fade_black")
            else 0.0
        )
        out_clip = prep_dir / f"{idx + 1:02d}_{shot.id}.mp4"
        prepared.append(prepare_shot_clip(shot, src, out_clip, post, fade_out_black_sec=fade_out_black))

    # Step 1: Concatenate all normalized shots (with dissolve support if configured)
    concat_mp4 = work_dir / "concat_base.mp4"
    if len(prepared) == 1:
        concat_mp4 = prepared[0].path
        overlaps = [0.0]
    else:
        overlaps = _concat_with_dissolves(prepared, concat_mp4, post)

    concat_info = probe_media(concat_mp4)
    total_dur = concat_info.duration

    # Step 2: Generate ASS + SRT subtitles aligned to speech windows & transition overlaps
    sub_events = build_subtitle_events(
        [(c.shot, c.duration) for c in prepared],
        crossfade_sec=0.0,
        speech_windows=[c.speech_window for c in prepared] if post.auto_align_subtitles else None,
        dissolve_overlaps=overlaps,
    )
    ass_path = work_dir / "subtitles.ass"
    srt_path = work_dir / "subtitles.srt"
    write_ass_file(
        sub_events,
        ass_path,
        style=post.subtitle_style,
        play_res_x=post.width,
        play_res_y=post.height,
    )
    write_srt_file(sub_events, srt_path)

    # Step 3: Final mix (dialogue loudness norm + looping BGM with sidechain ducking + subtitle burn-in)
    bgm_file = bgm_override or (Path(post.bgm_path) if post.bgm_path else None)
    has_bgm = bgm_file is not None and bgm_file.is_file()

    inputs = ["-i", str(concat_mp4)]
    if has_bgm:
        inputs.extend(["-stream_loop", "-1", "-i", str(bgm_file)])

    filter_parts: list[str] = []

    v_out = "0:v"
    if post.burn_subtitles and sub_events:
        escaped_ass = ffmpeg_escape_filter_path(ass_path)
        filter_parts.append(f"[0:v]ass='{escaped_ass}'[vout]")
        v_out = "[vout]"

    dlg_chain = "[0:a]aresample=48000,aformat=channel_layouts=stereo"
    if post.normalize_dialogue:
        dlg_chain += f",loudnorm=I={post.dialogue_target_lufs:.1f}:TP=-1.5:LRA=11"

    if has_bgm:
        fade_out_start = max(0.0, total_dur - post.bgm_fade_out_sec)
        bgm_base = (
            f"[1:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,"
            f"volume={post.bgm_volume_db:+.1f}dB,"
            f"afade=t=in:st=0:d={post.bgm_fade_in_sec:.2f},"
            f"afade=t=out:st={fade_out_start:.3f}:d={post.bgm_fade_out_sec:.2f}"
        )
        if post.bgm_ducking:
            filter_parts.append(f"{dlg_chain},asplit=2[dlg][dlg_sc]")
            filter_parts.append(f"{bgm_base}[bgm_pre]")
            filter_parts.append(
                "[bgm_pre][dlg_sc]sidechaincompress=threshold=0.03:ratio=4.5:attack=40:release=320[bgm_duck]"
            )
            filter_parts.append(
                "[dlg][bgm_duck]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[aout]"
            )
        else:
            filter_parts.append(f"{dlg_chain}[dlg]")
            filter_parts.append(f"{bgm_base}[bgm]")
            filter_parts.append(
                "[dlg][bgm]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[aout]"
            )
        a_out = "[aout]"
    else:
        filter_parts.append(f"{dlg_chain},alimiter=limit=0.95[aout]")
        a_out = "[aout]"

    output_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        *inputs,
        "-filter_complex",
        ";".join(filter_parts),
        "-map",
        v_out,
        "-map",
        a_out,
        "-c:v",
        "libx264",
        "-preset",
        post.preset,
        "-crf",
        str(post.crf),
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        "-shortest",
        str(output_mp4),
    ]
    run_ffmpeg(cmd)
    return output_mp4


def export_vertical_short(
    source_16x9_mp4: Path,
    output_9x16_mp4: Path,
    *,
    subtitle_ass_path: Optional[Path] = None,
    width: int = 1080,
    height: int = 1920,
    crf: int = 16,
    preset: str = "medium",
) -> Path:
    """Export a 9:16 TikTok/Douyin vertical short video from a 16:9 master with ambient blurred backdrop and crisp centered cinema frame."""
    output_9x16_mp4.parent.mkdir(parents=True, exist_ok=True)
    fg_h = int(round(width * 9 / 16))
    fg_h -= fg_h % 2
    y_offset = (height - fg_h) // 2

    vf_parts = [
        f"[0:v]split=2[bg_src][fg_src]",
        f"[bg_src]scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},boxblur=28:12,eq=brightness=-0.16:saturation=0.85[bg]",
        f"[fg_src]scale={width}:{fg_h}:force_original_aspect_ratio=decrease,pad={width}:{fg_h}:(ow-iw)/2:(oh-ih)/2:black[fg]",
        f"[bg][fg]overlay=0:{y_offset}[vcomp]",
    ]
    v_label = "[vcomp]"
    if subtitle_ass_path and subtitle_ass_path.is_file():
        escaped = ffmpeg_escape_filter_path(subtitle_ass_path)
        vf_parts.append(f"[vcomp]ass='{escaped}'[vout]")
        v_label = "[vout]"

    cmd = [
        "-i",
        str(source_16x9_mp4),
        "-filter_complex",
        ";".join(vf_parts),
        "-map",
        v_label,
        "-map",
        "0:a?",
        "-c:v",
        "libx264",
        "-preset",
        preset,
        "-crf",
        str(crf),
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        str(output_9x16_mp4),
    ]
    run_ffmpeg(cmd)
    return output_9x16_mp4
