from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class MediaInfo:
    path: Path
    duration: float
    width: int
    height: int
    fps: float
    has_audio: bool
    video_codec: str
    audio_codec: Optional[str]


def _candidate_dirs() -> list[Path]:
    dirs: list[Path] = []
    if env_dir := os.environ.get("FLOW_FFMPEG_DIR"):
        dirs.append(Path(env_dir))
    project_root = Path(__file__).resolve().parents[2]
    dirs.extend(
        [
            project_root / "tools" / "ffmpeg" / "bin",
            project_root / "tools" / "ffmpeg",
            Path(r"D:\Flow\tools\ffmpeg\bin"),
        ]
    )
    return dirs


def find_binary(name: str) -> str:
    """Locate ffmpeg or ffprobe executable from local tools dir first, then PATH, then imageio-ffmpeg."""
    exe_names = [f"{name}.exe", name] if os.name == "nt" else [name]
    for d in _candidate_dirs():
        for exe in exe_names:
            candidate = d / exe
            if candidate.is_file():
                return str(candidate)
    if found := shutil.which(name):
        return found
    if name == "ffmpeg":
        try:
            import imageio_ffmpeg  # type: ignore

            return imageio_ffmpeg.get_ffmpeg_exe()
        except Exception:
            pass
    raise FileNotFoundError(
        f"未找到 {name}。请安装 imageio-ffmpeg 或将 FFmpeg 解压至 D:\\Flow\\tools\\ffmpeg\\bin 或加入系统 PATH。"
    )


def run_ffmpeg(args: list[str], *, check: bool = True) -> subprocess.CompletedProcess[str]:
    ffmpeg = find_binary("ffmpeg")
    cmd = [ffmpeg, "-hide_banner", "-y", *args]
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=check,
    )


def _probe_via_ffmpeg_stderr(path: Path) -> MediaInfo:
    """Fallback media probe using `ffmpeg -i` when standalone ffprobe is unavailable."""
    res = run_ffmpeg(["-i", str(path)], check=False)
    err = res.stderr

    dur_m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", err)
    duration = (
        int(dur_m.group(1)) * 3600 + int(dur_m.group(2)) * 60 + float(dur_m.group(3))
        if dur_m
        else 0.0
    )

    v_line_m = re.search(r"Stream\s+#\d+:\d+.*?Video:\s*([^\s,]+)(.*)", err)
    if not v_line_m:
        raise ValueError(f"媒体文件不包含视频流: {path}")
    v_codec = v_line_m.group(1)
    v_rest = v_line_m.group(2)

    dim_m = re.search(r",\s*(\d{2,5})x(\d{2,5})(?:[\s,\[])", v_rest)
    if not dim_m:
        raise ValueError(f"无法解析视频分辨率: {path}")
    width, height = int(dim_m.group(1)), int(dim_m.group(2))

    fps_m = re.search(r"(\d+(?:\.\d+)?)\s*(?:fps|tbr)", v_rest)
    fps = round(float(fps_m.group(1)), 3) if fps_m else 30.0

    a_line_m = re.search(r"Stream\s+#\d+:\d+.*?Audio:\s*([^\s,]+)", err)
    has_audio = a_line_m is not None
    a_codec = a_line_m.group(1) if a_line_m else None

    return MediaInfo(
        path=path,
        duration=duration,
        width=width,
        height=height,
        fps=fps,
        has_audio=has_audio,
        video_codec=v_codec,
        audio_codec=a_codec,
    )


def probe_media(path: Path) -> MediaInfo:
    try:
        ffprobe = find_binary("ffprobe")
    except FileNotFoundError:
        return _probe_via_ffmpeg_stderr(path)

    cmd = [
        ffprobe,
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True)
    data = json.loads(res.stdout)
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v_stream:
        raise ValueError(f"媒体文件不包含视频流: {path}")

    fps_raw = v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate") or "30/1"
    if "/" in fps_raw:
        num, den = fps_raw.split("/", 1)
        fps = float(num) / float(den) if float(den) != 0 else 30.0
    else:
        fps = float(fps_raw)

    duration = float(data.get("format", {}).get("duration") or v_stream.get("duration") or 0.0)
    return MediaInfo(
        path=path,
        duration=duration,
        width=int(v_stream["width"]),
        height=int(v_stream["height"]),
        fps=round(fps, 3),
        has_audio=a_stream is not None,
        video_codec=str(v_stream.get("codec_name", "")),
        audio_codec=str(a_stream.get("codec_name")) if a_stream else None,
    )


def detect_crop_box(video_path: Path, sample_seconds: float = 12.0) -> Optional[str]:
    """Detect letterbox / black bars using ffmpeg cropdetect filter. Returns 'w:h:x:y' or None."""
    res = run_ffmpeg(
        [
            "-t",
            str(sample_seconds),
            "-i",
            str(video_path),
            "-vf",
            "cropdetect=24:2:0",
            "-f",
            "null",
            "-",
        ],
        check=False,
    )
    matches = re.findall(r"crop=(\d+:\d+:\d+:\d+)", res.stderr)
    if not matches:
        return None
    counts: dict[str, int] = {}
    for m in matches:
        counts[m] = counts.get(m, 0) + 1
    return max(counts.items(), key=lambda kv: kv[1])[0]


def extract_frame_at(video_path: Path, output_image: Path, timestamp_sec: float) -> Path:
    """Extract a single frame at an exact timestamp (clamped cleanly within video duration)."""
    info = probe_media(video_path)
    ts = max(0.0, min(timestamp_sec, max(0.0, info.duration - 0.04)))
    output_image.parent.mkdir(parents=True, exist_ok=True)
    run_ffmpeg(
        [
            "-ss",
            f"{ts:.3f}",
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            "-q:v",
            "2",
            str(output_image),
        ]
    )
    return output_image


def extract_last_frame(video_path: Path, output_image: Path, offset_from_end: float = 0.08) -> Path:
    """Extract a crisp frame near the end of a clip to chain as the Start Frame of the next shot."""
    info = probe_media(video_path)
    ts = max(0.0, info.duration - offset_from_end)
    return extract_frame_at(video_path, output_image, ts)


def detect_speech_window(
    video_path: Path,
    *,
    noise_db: float = -34.0,
    min_silence_sec: float = 0.18,
) -> Optional[tuple[float, float]]:
    """Estimate active speech/audio window (start_sec, end_sec) inside a prepared clip via FFmpeg silencedetect."""
    info = probe_media(video_path)
    if not info.has_audio or info.duration <= 0.3:
        return None

    res = run_ffmpeg(
        [
            "-i",
            str(video_path),
            "-af",
            f"silencedetect=noise={noise_db}dB:d={min_silence_sec}",
            "-f",
            "null",
            "-",
        ],
        check=False,
    )
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", res.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", res.stderr)]

    # Build silent intervals
    silences: list[tuple[float, float]] = []
    for idx, s in enumerate(starts):
        e = ends[idx] if idx < len(ends) else info.duration
        silences.append((s, e))

    # Derive non-silent (speech) spans
    active: list[tuple[float, float]] = []
    cursor = 0.0
    for s, e in sorted(silences):
        if s > cursor + 0.08:
            active.append((cursor, s))
        cursor = max(cursor, e)
    if info.duration > cursor + 0.08:
        active.append((cursor, info.duration))

    if not active:
        return None
    speech_start = max(0.05, active[0][0] - 0.05)
    speech_end = min(info.duration - 0.04, active[-1][1] + 0.08)
    if speech_end - speech_start < 0.25:
        return None
    return (speech_start, speech_end)


def extract_reference_frames(
    video_path: Path,
    output_dir: Path,
    *,
    timestamps: Optional[list[float]] = None,
    count: int = 8,
    crop_letterbox: bool = True,
) -> list[Path]:
    """Extract clean reference frames from a reference video (auto-cropping black bars) to seed Flow Ingredients."""
    info = probe_media(video_path)
    output_dir.mkdir(parents=True, exist_ok=True)
    crop_box = detect_crop_box(video_path) if crop_letterbox else None

    if not timestamps:
        step = info.duration / (count + 1)
        timestamps = [round(step * (i + 1), 2) for i in range(count)]

    outputs: list[Path] = []
    for idx, ts in enumerate(timestamps, start=1):
        out_file = output_dir / f"ref_{idx:02d}_{ts:05.2f}s.png"
        vf_args = ["-vf", f"crop={crop_box}"] if crop_box else []
        run_ffmpeg(
            [
                "-ss",
                f"{min(ts, max(0.0, info.duration - 0.05)):.3f}",
                "-i",
                str(video_path),
                *vf_args,
                "-frames:v",
                "1",
                str(out_file),
            ]
        )
        outputs.append(out_file)
    return outputs
