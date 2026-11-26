from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from flow_studio.models import ShotSpec, SubtitleStyle


@dataclass
class SubtitleEvent:
    start_sec: float
    end_sec: float
    text: str
    speaker: str = ""


def _fmt_ass_time(sec: float) -> str:
    sec = max(0.0, sec)
    hours = int(sec // 3600)
    minutes = int((sec % 3600) // 60)
    seconds = int(sec % 60)
    centis = int(round((sec - int(sec)) * 100))
    if centis >= 100:
        seconds += 1
        centis = 0
    return f"{hours}:{minutes:02d}:{seconds:02d}.{centis:02d}"


def _fmt_srt_time(sec: float) -> str:
    sec = max(0.0, sec)
    hours = int(sec // 3600)
    minutes = int((sec % 3600) // 60)
    seconds = int(sec % 60)
    millis = int(round((sec - int(sec)) * 1000))
    if millis >= 1000:
        seconds += 1
        millis = 0
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{millis:03d}"


def _escape_ass_text(text: str) -> str:
    return text.replace("\\", r"\\").replace("{", r"\{").replace("}", r"\}").replace("\n", r"\N")


def build_subtitle_events(
    shots_with_durations: list[tuple[ShotSpec, float]],
    *,
    crossfade_sec: float = 0.0,
    speech_windows: Optional[list[Optional[tuple[float, float]]]] = None,
    dissolve_overlaps: Optional[list[float]] = None,
) -> list[SubtitleEvent]:
    """Compute global timeline subtitle events from per-shot DialogueLine entries and optional speech windows."""
    events: list[SubtitleEvent] = []
    cursor = 0.0

    for idx, (shot, dur) in enumerate(shots_with_durations):
        if idx > 0:
            overlap = dissolve_overlaps[idx] if (dissolve_overlaps and idx < len(dissolve_overlaps)) else crossfade_sec
            if overlap > 0:
                cursor = max(0.0, cursor - overlap)

        lines = [d for d in shot.dialogue if d.text.strip()]
        if lines and dur > 0.2:
            win = speech_windows[idx] if (speech_windows and idx < len(speech_windows)) else None
            if win is not None:
                lead_pad = max(0.04, min(win[0], dur * 0.6))
                tail_end = max(lead_pad + 0.2, min(win[1], dur - 0.04))
                usable = max(0.2, tail_end - lead_pad)
            else:
                lead_pad = min(0.15, dur * 0.08)
                tail_pad = min(0.12, dur * 0.06)
                usable = max(0.2, dur - lead_pad - tail_pad)

            total_chars = sum(max(1, len(line.text.strip())) for line in lines)
            local_cursor = lead_pad

            for line in lines:
                char_share = max(1, len(line.text.strip())) / total_chars
                auto_span = usable * char_share

                start_local = line.start_offset if line.start_offset is not None else local_cursor
                if line.end_offset is not None:
                    end_local = line.end_offset
                else:
                    end_local = min(dur - 0.04, start_local + auto_span)

                if end_local <= start_local + 0.08:
                    end_local = min(dur, start_local + 0.35)

                events.append(
                    SubtitleEvent(
                        start_sec=cursor + start_local,
                        end_sec=cursor + end_local,
                        text=line.text.strip(),
                        speaker=line.speaker,
                    )
                )
                local_cursor = end_local

        cursor += dur

    return events


def write_ass_file(
    events: list[SubtitleEvent],
    output_path: Path,
    *,
    style: SubtitleStyle,
    play_res_x: int = 1920,
    play_res_y: int = 1080,
) -> Path:
    """Write a stylized ASS subtitle file matching anime short-drama broadcast styling."""
    bold_flag = -1 if style.bold else 0
    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {play_res_x}\n"
        f"PlayResY: {play_res_y}\n"
        "ScaledBorderAndShadow: yes\n"
        "WrapStyle: 0\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Default,{style.font_name},{style.font_size},{style.primary_color},&H000000FF,"
        f"{style.outline_color},{style.back_color},{bold_flag},0,0,0,100,100,0.8,0,1,"
        f"{style.outline:.1f},{style.shadow:.1f},{style.alignment},{style.margin_l},{style.margin_r},{style.margin_v},1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    rows = []
    for ev in events:
        rows.append(
            f"Dialogue: 0,{_fmt_ass_time(ev.start_sec)},{_fmt_ass_time(ev.end_sec)},Default,{ev.speaker},0,0,0,,{_escape_ass_text(ev.text)}"
        )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(header + "\n".join(rows) + "\n", encoding="utf-8-sig")
    return output_path


def write_srt_file(events: list[SubtitleEvent], output_path: Path) -> Path:
    blocks = []
    for i, ev in enumerate(events, start=1):
        blocks.append(
            f"{i}\n{_fmt_srt_time(ev.start_sec)} --> {_fmt_srt_time(ev.end_sec)}\n{ev.text}\n"
        )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(blocks), encoding="utf-8")
    return output_path


def ffmpeg_escape_filter_path(path: Path) -> str:
    """Escape a Windows or POSIX absolute path for FFmpeg's libass/subtitles filter."""
    s = path.resolve().as_posix()
    s = s.replace("\\", "/").replace(":", r"\:").replace("'", r"\'")
    return s
