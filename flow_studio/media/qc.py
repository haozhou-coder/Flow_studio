from __future__ import annotations

import hashlib
import math
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Optional

from PIL import Image, ImageDraw, ImageFont

from flow_studio.media.composer import compute_editorial_cut_end
from flow_studio.media.ffmpeg_utils import detect_speech_window, extract_frame_at, find_binary, probe_media
from flow_studio.media.pose import is_sanitized_pose_path, load_pose_catalog
from flow_studio.models import EpisodeRunState, EpisodeStoryboard, SeriesConfig, ShotSpec


@dataclass
class ContinuityFinding:
    severity: Literal["error", "warning", "info"]
    shot_id: str
    code: str
    message: str


# Battle-tested cross-modal Prompt Poison-Word guardrails learned from v01-v10b & canon_v01-v05 visual convergence bench:
# (phrase_lower, diagnostic_reason)
PROMPT_POISON_WORDS: tuple[tuple[str, str], ...] = (
    ("heavy-lidded", "易将青春少女老成 24 岁疲惫/腹黑御姐，请改用 bright poised open almond gaze"),
    ("narrowed vertically", "易把眼睛压扁成冷峻狭长眯眼，请改用 generous luminous iris height"),
    ("cat-like smirk", "易触发成熟冷笑与嘴角深坑，请改用 gossamer-thin gently upturned girlish micro-smile"),
    ("scheming", "易触发反派/城府表情，请改用 bright spirited playfully teasing"),
    ("smug", "易触发油腻/熟女得意冷笑，请改用 holding back a clever playful giggle"),
    ("sly fox", "易触发熟女/反派腹黑表情，请改用 playful spirited teasing sparkle"),
    ("seductive", "易把少女青春气质拉偏成成熟风尘感，请改用 confident poised youthful charisma"),
    ("lace-like", "极易在发丝/额头上长出真实半透明蕾丝花边伪影，请改用 crisp intersecting angled multi-strand cast shadows"),
    ("patterned highlight", "易在发丝生成诡异贴纸花纹，请改用 clean solid silky hair ribbons"),
    ("cel-shaded", "易锁死老式 TV 番粗黑描边与锯齿高光，请改用 semi-lineless painterly 3D-NPR anime CG"),
    ("kyoto animation", "易诱发传统 2D 平涂黑线先验，请改用 Wuthering Waves semi-lineless painterly anime CG"),
    ("anime lineart", "易激活粗黑漫画描边，请改用 hair-thin (~0.5px) dissolving colored edges"),
    ("thick black outline", "易激活粗黑漫画墨线（含负向词误触发风险），请改用 hair-thin dissolving colored edges"),
    ("glossy plastic", "易触发廉价塑料反光，请改用 refined breathable matte woven fabrics"),
    ("hyper-sharp yarn fuzz", "易造成衣物噪点发塑，请改用 fine matte woven cloth texture"),
    ("over-rendered ue5 pores", "易导致人脸发脏显老，请改用 luminous translucent porcelain skin"),
    ("smiling crescent", "易诱发标准二次元闭眼 wink（^_^），若需睁眼透金光请改用 BOTH eyes open and gleaming"),
    ("champagne-white", "极易把冷雪白织物/过膝袜染成发黄香槟色，请改用 pure cool snow-white soft matte-opaque fabric (#F4F7FC)"),
    ("silk-satin", "极易把哑光白袜/织物渲染成油光反光乳胶，请改用 soft matte-opaque fabric with cool lavender-grey shading"),
    ("warm-ivory", "易令冷白官服发黄显旧，请改用 crisp cool snow-white matte fabric"),
    ("zero x-crossing", "反向粉象效应反而诱发双腿 X 型交叉，请正向描述 both legs standing openly separated side-by-side with a clean dark gap"),
    ("steps forward", "站姿母卡易诱发跨步交叉腿与下肢显短，请改用 openly separated side-by-side poised stance"),
    ("cheek hollow", "极易把 18 岁库洛少年男主画老成 28+ 瘦削沧桑熟男，请改用 smooth softly full luminous porcelain cheeks"),
    ("chiseled jaw", "易将清秀少年 V 脸拉成方硬熟男下颌，请改用 soft delicate narrow V-tapered teenage jawline"),
    ("sculpted jawline", "易触发硬朗成年男性骨相拉老脸龄，请改用 soft delicate narrow V-tapered teenage jawline"),
    ("neck tendons", "易拉出粗糙成年肌肉筋条破坏少年感，请改用 smooth slender youthful neck"),
    ("broad masculine shoulders", "易把 7.3 头身窄肩少年拉成 8.3 头身宽肩社畜，请改用 compact sleek teenage shoulders (~2.0x head width)"),
)


def _scan_poison_words(text: str) -> list[tuple[str, str]]:
    """Detect positive-context poison words while ignoring explicit 'no/not/zero <phrase>' negations."""
    lo = (text or "").lower()
    hits: list[tuple[str, str]] = []
    for phrase, reason in PROMPT_POISON_WORDS:
        if phrase not in lo:
            continue
        # Special case: explicit negative phrase 'zero x-crossing' itself IS the pink-elephant trigger
        if phrase.startswith("zero "):
            hits.append((phrase, reason))
            continue
        # Allow explicit negation such as "no cel-shaded", "not cel-shaded", "never heavy-lidded"
        neg_pat = re.compile(rf"\b(?:no|not|never|zero|without)\s+(?:flat\s+)?(?:tv-anime\s+)?{re.escape(phrase)}\b")
        cleaned = neg_pat.sub("", lo)
        if phrase in cleaned:
            hits.append((phrase, reason))
    return hits


def validate_storyboard_continuity(
    series: SeriesConfig,
    ep: EpisodeStoryboard,
    series_dir: Path,
    ep_dir: Path,
) -> list[ContinuityFinding]:
    """Run static pre-flight continuity & production checks before spending any Flow credits."""
    findings: list[ContinuityFinding] = []
    seen_ids: set[str] = set()
    shot_map: dict[str, ShotSpec] = {}
    est_total_sec = 0.0
    prev_scene: Optional[str] = None
    scene_first_shot: dict[str, str] = {}

    # Check series visual_style art_style poison words
    for phrase, reason in _scan_poison_words(series.visual_style.art_style):
        findings.append(
            ContinuityFinding(
                "warning",
                "SERIES",
                "PROMPT_POISON_WORD",
                f"series.visual_style.art_style 命中跨模态毒词 '{phrase}'：{reason}",
            )
        )

    pose_catalog = load_pose_catalog(series_dir / "assets" / "poses" / "charadb_catalog.json")

    # Check series reference assets, prompt poison words & scene scale anchors
    for cid, char in series.characters.items():
        if not char.reference_images:
            findings.append(ContinuityFinding("warning", "SERIES", "NO_CHAR_REF", f"角色 '{cid}' 未配置参考图"))
        for raw in char.reference_images:
            p = Path(raw) if Path(raw).is_absolute() else (series_dir / raw).resolve()
            if not p.is_file():
                findings.append(ContinuityFinding("error", "SERIES", "MISSING_CHAR_REF", f"角色 '{cid}' 参考图不存在: {raw}"))
        for field_name, field_val in (("acting_habits", char.acting_habits), ("appearance", char.appearance)):
            for phrase, reason in _scan_poison_words(field_val):
                findings.append(
                    ContinuityFinding(
                        "warning",
                        "SERIES",
                        "PROMPT_POISON_WORD",
                        f"角色 '{cid}' {field_name} 命中跨模态毒词 '{phrase}'：{reason}",
                    )
                )

    used_scenes = {s.scene for s in ep.shots if s.scene}
    for sid in sorted(used_scenes):
        if sid in series.scenes and series.scenes[sid].angles and not series.scenes[sid].scale_anchors.strip():
            findings.append(
                ContinuityFinding(
                    "info",
                    "SERIES",
                    "NO_SCALE_ANCHOR",
                    f"多机位场景 '{sid}' 建议填写 scale_anchors（门把手/家具高度锚点），防止人物身高与家具比例漂移",
                )
            )

    for idx, shot in enumerate(ep.shots):
        if shot.id in seen_ids:
            findings.append(ContinuityFinding("error", shot.id, "DUP_SHOT_ID", f"镜头 ID 重复: {shot.id}"))

        # Duration calculation
        dur = shot.target_duration or (
            (shot.trim_end - shot.trim_start) / shot.speed if shot.trim_end else 4.0
        )
        est_total_sec += dur
        if dur > 7.5:
            findings.append(
                ContinuityFinding(
                    "warning",
                    shot.id,
                    "SHOT_TOO_LONG",
                    f"单镜成片时长 {dur:.1f}s 接近/超过 Omni/Veo 原始 ~7.9s 上限，建议拆分为连续尾帧双镜",
                )
            )

        # Character & scene validity
        for cid in shot.characters:
            if cid not in series.characters:
                findings.append(ContinuityFinding("error", shot.id, "UNKNOWN_CHAR", f"未定义角色 ID: {cid}"))

        if shot.scene:
            if shot.scene not in series.scenes:
                findings.append(ContinuityFinding("error", shot.id, "UNKNOWN_SCENE", f"未定义场景 ID: {shot.scene}"))
            else:
                sc = series.scenes[shot.scene]
                if shot.scene_angle and shot.scene_angle not in sc.angles:
                    findings.append(
                        ContinuityFinding(
                            "error",
                            shot.id,
                            "UNKNOWN_ANGLE",
                            f"场景 '{shot.scene}' 未定义机位 '{shot.scene_angle}'（可选：{list(sc.angles.keys())}）",
                        )
                    )
                elif sc.angles and not shot.scene_angle:
                    findings.append(
                        ContinuityFinding(
                            "warning",
                            shot.id,
                            "MISSING_SCENE_ANGLE",
                            f"场景 '{shot.scene}' 已配置多机位空景库，但本镜未指定 scene_angle，可能增加背景漂移风险",
                        )
                    )

        # Blocking axis & prop state checks (crucial for 120s continuity)
        if not shot.blocking_axis:
            findings.append(
                ContinuityFinding(
                    "warning",
                    shot.id,
                    "NO_BLOCKING_AXIS",
                    "未填写 blocking_axis（180° 轴线/左右朝向/坐站体态锁），长片容易出现左右镜像或视线反向",
                )
            )
        if not shot.prop_state:
            findings.append(
                ContinuityFinding(
                    "info",
                    shot.id,
                    "NO_PROP_STATE",
                    "未填写 prop_state（道具/手部状态守恒说明）",
                )
            )

        # Continuity ref validation + ViMax Camera Tree anti-contamination check
        for ref_id in shot.continuity_refs:
            if ref_id not in seen_ids:
                findings.append(
                    ContinuityFinding(
                        "error",
                        shot.id,
                        "INVALID_CONT_REF",
                        f"continuity_refs 引用了不存在或排在后面的镜头 '{ref_id}'",
                    )
                )
            else:
                ref_shot = shot_map.get(ref_id)
                if ref_shot is not None:
                    # Note N-01 hard gate: chained shots produce no independent keyframe in Phase 4!
                    if ref_shot.chain_from_prev_last_frame and not shot.chain_from_prev_last_frame:
                        findings.append(
                            ContinuityFinding(
                                "error",
                                shot.id,
                                "CHAIN_CONT_REF_INVALID",
                                f"continuity_refs 引用了尾帧链镜头 '{ref_id}'（chain_from_prev_last_frame=true），"
                                f"该镜在 Phase 4 不生成独立关键帧，将导致参考图静默丢失！请改引其上游实拍母镜",
                            )
                        )
                    if shot.shot_size == "wide" and ref_shot.shot_size in ("close_up", "detail"):
                        findings.append(
                            ContinuityFinding(
                                "warning",
                                shot.id,
                                "CAMERA_TREE_CONFLICT",
                                f"广角/全景镜 {shot.id} 在 continuity_refs 中引用了特写镜 '{ref_id}' ({ref_shot.shot_size})，"
                                f"违反相机包含树规则，极易导致构图挤压与家具重影；请改引同场景全景/中景母镜",
                            )
                        )

        if shot.chain_from_shot and shot.chain_from_shot not in seen_ids:
            findings.append(
                ContinuityFinding(
                    "error",
                    shot.id,
                    "INVALID_CHAIN_SHOT",
                    f"chain_from_shot 引用了不存在或排在后面的镜头 '{shot.chain_from_shot}'",
                )
            )

        if shot.chain_from_prev_last_frame and idx == 0:
            findings.append(
                ContinuityFinding("error", shot.id, "CHAIN_FIRST_SHOT", "第 1 镜不能设置 chain_from_prev_last_frame=true")
            )

        # Warn if same scene repeats without continuity_refs, chaining, or multi-angle empty plate
        if shot.scene:
            has_multi_angle_plate = bool(
                shot.scene in series.scenes and shot.scene_angle and shot.scene_angle in series.scenes[shot.scene].angles
            )
            if shot.scene in scene_first_shot:
                if (
                    not shot.continuity_refs
                    and not shot.chain_from_prev_last_frame
                    and not shot.chain_from_shot
                    and not shot.start_frame
                    and not has_multi_angle_plate
                ):
                    findings.append(
                        ContinuityFinding(
                            "warning",
                            shot.id,
                            "NO_SCENE_ANCHOR",
                            f"与 {scene_first_shot[shot.scene]} 同属场景 '{shot.scene}'，但未设置 continuity_refs 或尾帧衔接，易导致环境/服饰漂移",
                        )
                    )
            else:
                scene_first_shot[shot.scene] = shot.id

            if prev_scene and prev_scene != shot.scene and shot.transition_in == "cut":
                findings.append(
                    ContinuityFinding(
                        "info",
                        shot.id,
                        "SCENE_HARD_CUT",
                        f"场景从 '{prev_scene}' 切至 '{shot.scene}' 使用硬切；如属跨幕/跨时间转场，建议设为 fade_black 或 dissolve",
                    )
                )
            prev_scene = shot.scene

        # Dialogue length & pacing formula check (absorbed from huobao-drama: chars / 4.5 + 1.3s acting margin)
        total_spoken_chars = 0
        for dl in shot.dialogue:
            if dl.speaker != "narrator" and dl.speaker not in series.characters:
                findings.append(
                    ContinuityFinding("error", shot.id, "UNKNOWN_SPEAKER", f"台词说话人 '{dl.speaker}' 未在 series.yaml 定义")
                )
            clean_len = len(dl.text.strip())
            spoken_only = len([ch for ch in dl.text if ch.isalnum()])
            total_spoken_chars += spoken_only
            if clean_len > 20:
                findings.append(
                    ContinuityFinding(
                        "warning",
                        shot.id,
                        "LONG_DIALOGUE",
                        f"单句台词过长 ({clean_len} 字)：\"{dl.text[:18]}…\"，易导致 Veo/Omni 抢拍吞字，建议拆分",
                    )
                )
        if total_spoken_chars > 0:
            min_needed = total_spoken_chars / 4.5 + 1.3
            if dur < min_needed:
                findings.append(
                    ContinuityFinding(
                        "warning",
                        shot.id,
                        "DIALOGUE_PACING_TIGHT",
                        f"对白净字数 {total_spoken_chars} 字至少需 {min_needed:.1f}s（按 4.5字/秒+1.3s 表演余量），当前 target_duration={dur:.1f}s 偏紧",
                    )
                )

        if shot.start_frame:
            sp = Path(shot.start_frame) if Path(shot.start_frame).is_absolute() else (ep_dir / shot.start_frame).resolve()
            if not sp.is_file():
                findings.append(ContinuityFinding("error", shot.id, "MISSING_START_FRAME", f"start_frame 不存在: {shot.start_frame}"))

        # v5.0: Dedicated sanitized pose_ref & charadb conflict guardrails
        if shot.pose_ref:
            p_ep = Path(shot.pose_ref) if Path(shot.pose_ref).is_absolute() else (ep_dir / shot.pose_ref).resolve()
            p_series = (series_dir / shot.pose_ref).resolve()
            pose_resolved = p_ep if p_ep.is_file() else (p_series if p_series.is_file() else None)
            if pose_resolved is None:
                findings.append(ContinuityFinding("error", shot.id, "MISSING_POSE_REF", f"pose_ref 不存在: {shot.pose_ref}"))
            else:
                if not is_sanitized_pose_path(pose_resolved):
                    findings.append(
                        ContinuityFinding(
                            "error",
                            shot.id,
                            "UNSANITIZED_POSE_REF",
                            f"pose_ref '{pose_resolved.name}' 未经脱壳净化（须位于 sanitized/ 或为 depth_* / *_blue_sketch / *_skeleton），严禁直喂 charadb 彩色原图污染母卡！",
                        )
                    )
                entry = pose_catalog.get(pose_resolved.stem) or pose_catalog.get(shot.pose_ref)
                if entry is not None:
                    is_male_only = bool(shot.characters) and all("rover" in cid.lower() for cid in shot.characters)
                    if entry.gender == "female" and is_male_only:
                        findings.append(
                            ContinuityFinding(
                                "warning",
                                shot.id,
                                "POSE_CONFLICT",
                                f"男性单人镜挂载了女性体态姿势卡 '{entry.id}'，易引发腰臀骨架女性化污染，请换用纯骨架或男性姿势卡",
                            )
                        )
                    if not entry.mouth_clear and shot.dialogue:
                        findings.append(
                            ContinuityFinding(
                                "warning",
                                shot.id,
                                "POSE_CONFLICT",
                                f"有台词镜头挂载了遮口姿势卡 '{entry.id}'（mouth_clear=false），易遮挡口型与下巴",
                            )
                        )
                    prop_lo = (shot.prop_state or "").lower()
                    holds_prop = any(k in prop_lo for k in ("holds ", "holding ", "pinches", "grips", "card", "bag", "mug"))
                    if not entry.hands_free and holds_prop:
                        findings.append(
                            ContinuityFinding(
                                "warning",
                                shot.id,
                                "POSE_CONFLICT",
                                f"持道具镜头挂载了手部占满姿势卡 '{entry.id}'（hands_free=false），易引发手指/道具穿模冲突",
                            )
                        )

        # Prompt poison-word & raw charadb private-ID guardrail (v5.0: scan ALL prompt fields!)
        raw_charadb_pat = re.compile(r"\bcharadb\s+p\d+", flags=re.IGNORECASE)
        for field_name, field_val in (
            ("keyframe_prompt", shot.keyframe_prompt),
            ("end_keyframe_prompt", shot.end_keyframe_prompt),
            ("video_prompt", shot.video_prompt),
            ("performance_notes", shot.performance_notes),
        ):
            for phrase, reason in _scan_poison_words(field_val or ""):
                findings.append(
                    ContinuityFinding(
                        "warning",
                        shot.id,
                        "PROMPT_POISON_WORD",
                        f"{field_name} 命中跨模态毒词 '{phrase}'：{reason}",
                    )
                )
            if field_val and raw_charadb_pat.search(field_val):
                findings.append(
                    ContinuityFinding(
                        "warning",
                        shot.id,
                        "RAW_CHARADB_ID_IN_PROMPT",
                        f"{field_name} 包含无效网站私有编号（charadb Pxxx），生图模型无法识别，请改用 shot.pose_ref + shot.pose_tags 英文姿势词",
                    )
                )

        seen_ids.add(shot.id)
        shot_map[shot.id] = shot

    # Check total duration vs target_duration_sec
    if abs(est_total_sec - ep.target_duration_sec) > max(18.0, ep.target_duration_sec * 0.2):
        findings.append(
            ContinuityFinding(
                "warning",
                "EPISODE",
                "DURATION_MISMATCH",
                f"预计成片总时长 {est_total_sec:.1f}s，与目标 {ep.target_duration_sec}s 偏差较大",
            )
        )
    else:
        findings.append(
            ContinuityFinding(
                "info",
                "EPISODE",
                "DURATION_OK",
                f"预计总时长 {est_total_sec:.1f}s（目标 {ep.target_duration_sec}s，共 {len(ep.shots)} 镜）",
            )
        )

    return findings


def _load_font(size: int) -> ImageFont.ImageFont:
    for candidate in (
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ):
        if Path(candidate).is_file():
            try:
                return ImageFont.truetype(candidate, size=size)
            except Exception:
                continue
    return ImageFont.load_default()


def _truncate(text: str, max_chars: int) -> str:
    text = " ".join(text.split())
    return text if len(text) <= max_chars else text[: max_chars - 1] + "…"


def build_keyframe_contact_sheets(
    ep: EpisodeStoryboard,
    state: EpisodeRunState,
    output_dir: Path,
    *,
    cols: int = 3,
    rows_per_page: int = 3,
    tile_width: int = 440,
    fmt: Literal["jpeg", "png"] = "jpeg",
    quality: int = 86,
) -> list[Path]:
    """Stitch all generated keyframes (and scene plates) into labeled Continuity Audit Contact Sheets."""
    output_dir.mkdir(parents=True, exist_ok=True)
    items: list[tuple[str, str, Optional[Path], bool]] = []

    for plate_key, plate_path in state.scene_plates.items():
        p = Path(plate_path)
        items.append((f"[PLATE] {plate_key}", "Empty Establishing Plate (0-credit)", p if p.is_file() else None, False))

    for shot in ep.shots:
        rec = state.shots.get(shot.id)
        kf = Path(rec.keyframe_path) if (rec and rec.keyframe_path) else None
        scene_tag = f"{shot.scene or '-'}:{shot.scene_angle or 'default'}"
        chars_tag = ",".join(shot.characters) or "-"
        dlg = " / ".join(d.text for d in shot.dialogue) if shot.dialogue else "(无台词)"
        is_chained = bool(shot.chain_from_prev_last_frame or shot.chain_from_shot)
        sub = f"{scene_tag} | [{chars_tag}] | {dlg}"
        items.append((f"{shot.id} · {shot.title or shot.id}", sub, kf if (kf and kf.is_file()) else None, is_chained))
        if rec and rec.end_keyframe_path and Path(rec.end_keyframe_path).is_file():
            items.append((f"{shot.id} [END FRAME]", f"End keyframe for {shot.id}", Path(rec.end_keyframe_path), False))

    if not items:
        return []

    is_vertical = ep.aspect_ratio == "9:16"
    if is_vertical:
        cols = 5
        rows_per_page = 2
        tile_width = 360
        tile_h = 640
    else:
        tile_h = int(round(tile_width * 9 / 16))
    caption_h = 64
    pad = 16
    per_page = cols * rows_per_page
    pages = math.ceil(len(items) / per_page)
    font_title = _load_font(20)
    font_sub = _load_font(15)
    written: list[Path] = []

    for page_idx in range(pages):
        chunk = items[page_idx * per_page : (page_idx + 1) * per_page]
        actual_rows = math.ceil(len(chunk) / cols)
        sheet_w = pad + cols * (tile_width + pad)
        sheet_h = 56 + pad + actual_rows * (tile_h + caption_h + pad)
        canvas = Image.new("RGB", (sheet_w, sheet_h), (18, 20, 26))
        draw = ImageDraw.Draw(canvas)

        header = f"CONTINUITY AUDIT SHEET · {ep.episode_id} · {ep.title} (Page {page_idx + 1}/{pages})"
        draw.text((pad, 16), _truncate(header, 110), fill=(235, 240, 250), font=font_title)

        for local_i, (title, sub, img_path, is_chained) in enumerate(chunk):
            r = local_i // cols
            c = local_i % cols
            x0 = pad + c * (tile_width + pad)
            y0 = 56 + pad + r * (tile_h + caption_h + pad)

            if img_path and img_path.is_file():
                with Image.open(img_path) as im:
                    im_rgb = im.convert("RGB").resize((tile_width, tile_h), Image.Resampling.LANCZOS)
                    canvas.paste(im_rgb, (x0, y0))
            elif is_chained:
                draw.rectangle([x0, y0, x0 + tile_width, y0 + tile_h], fill=(28, 38, 48), outline=(72, 168, 200), width=2)
                draw.text(
                    (x0 + 24, y0 + tile_h // 2 - 22),
                    "AUTO-CHAIN FROM PREV VIDEO CUT",
                    fill=(120, 224, 248),
                    font=font_title,
                )
                draw.text(
                    (x0 + 24, y0 + tile_h // 2 + 10),
                    "Extracted at exact editorial cut point in Phase 4",
                    fill=(170, 195, 210),
                    font=font_sub,
                )
            else:
                draw.rectangle([x0, y0, x0 + tile_width, y0 + tile_h], fill=(42, 46, 56), outline=(120, 70, 70), width=2)
                draw.text((x0 + 20, y0 + tile_h // 2 - 12), "MISSING KEYFRAME", fill=(230, 120, 120), font=font_title)

            draw.rectangle([x0, y0 + tile_h, x0 + tile_width, y0 + tile_h + caption_h], fill=(28, 32, 42))
            draw.text((x0 + 10, y0 + tile_h + 6), _truncate(title, 44), fill=(250, 214, 120), font=font_title)
            draw.text((x0 + 10, y0 + tile_h + 34), _truncate(sub, 58), fill=(205, 212, 224), font=font_sub)

        ext = "jpg" if fmt == "jpeg" else "png"
        out_path = output_dir / f"{ep.episode_id}_keyframes_qc_p{page_idx + 1:02d}.{ext}"
        if fmt == "jpeg":
            if canvas.width > 1440:
                new_h = int(round(canvas.height * (1440 / canvas.width)))
                canvas = canvas.resize((1440, new_h), Image.Resampling.LANCZOS)
            canvas.save(out_path, format="JPEG", quality=quality, optimize=True)
        else:
            canvas.save(out_path, format="PNG")
        written.append(out_path)

    return written


def build_video_strip_sheets(
    ep: EpisodeStoryboard,
    state: EpisodeRunState,
    output_dir: Path,
    *,
    shots_per_page: int = 6,
    frame_width: int = 420,
    fmt: Literal["jpeg", "png"] = "jpeg",
    quality: int = 86,
) -> list[Path]:
    """Extract Start / Mid / Exact-Cut-End frames for every generated video clip to inspect motion/cut continuity."""
    output_dir.mkdir(parents=True, exist_ok=True)
    tmp_dir = output_dir / "_strip_frames"
    tmp_dir.mkdir(parents=True, exist_ok=True)

    rows: list[tuple[ShotSpec, list[Optional[Path]]]] = []
    for shot in ep.shots:
        rec = state.shots.get(shot.id)
        vid = Path(rec.raw_video_path) if (rec and rec.raw_video_path) else None
        if not vid or not vid.is_file():
            continue
        info = probe_media(vid)
        t_start = min(shot.trim_start, max(0.0, info.duration - 0.1))
        t_end = max(t_start + 0.1, compute_editorial_cut_end(shot, info.duration) - 0.04)
        t_mid = (t_start + t_end) / 2.0

        f_start = extract_frame_at(vid, tmp_dir / f"{shot.id}_0start.png", t_start)
        f_mid = extract_frame_at(vid, tmp_dir / f"{shot.id}_1mid.png", t_mid)
        f_end = extract_frame_at(vid, tmp_dir / f"{shot.id}_2end.png", t_end)
        rows.append((shot, [f_start, f_mid, f_end]))

    if not rows:
        return []

    if ep.aspect_ratio == "9:16":
        frame_width = 270
        frame_h = 480
        shots_per_page = 4
    else:
        frame_h = int(round(frame_width * 9 / 16))
    pad = 12
    label_h = 34
    font_title = _load_font(18)
    pages = math.ceil(len(rows) / shots_per_page)
    written: list[Path] = []

    for page_idx in range(pages):
        chunk = rows[page_idx * shots_per_page : (page_idx + 1) * shots_per_page]
        sheet_w = pad + 3 * (frame_width + pad)
        sheet_h = 52 + pad + len(chunk) * (frame_h + label_h + pad)
        canvas = Image.new("RGB", (sheet_w, sheet_h), (16, 18, 24))
        draw = ImageDraw.Draw(canvas)
        draw.text(
            (pad, 14),
            f"VIDEO MOTION & CUT-POINT QC · {ep.episode_id} (Start | Mid | Exact Cut End) · Page {page_idx + 1}/{pages}",
            fill=(235, 240, 250),
            font=font_title,
        )

        for r_idx, (shot, frames) in enumerate(chunk):
            y_label = 52 + pad + r_idx * (frame_h + label_h + pad)
            y_img = y_label + label_h
            lbl = f"{shot.id} · {shot.title} | scene={shot.scene}:{shot.scene_angle or 'default'} | chain={shot.chain_from_prev_last_frame}"
            draw.text((pad, y_label + 6), _truncate(lbl, 110), fill=(250, 214, 120), font=font_title)
            for c_idx, fp in enumerate(frames):
                x0 = pad + c_idx * (frame_width + pad)
                if fp and fp.is_file():
                    with Image.open(fp) as im:
                        canvas.paste(im.convert("RGB").resize((frame_width, frame_h), Image.Resampling.LANCZOS), (x0, y_img))

        ext = "jpg" if fmt == "jpeg" else "png"
        out_path = output_dir / f"{ep.episode_id}_videos_qc_p{page_idx + 1:02d}.{ext}"
        if fmt == "jpeg":
            if canvas.width > 1440:
                new_h = int(round(canvas.height * (1440 / canvas.width)))
                canvas = canvas.resize((1440, new_h), Image.Resampling.LANCZOS)
            canvas.save(out_path, format="JPEG", quality=quality, optimize=True)
        else:
            canvas.save(out_path, format="PNG")
        written.append(out_path)

    return written


def build_forensic_comparison(
    ref_path: Path,
    gen_path: Path,
    output_path: Path,
    *,
    ref_label: str = "REF",
    gen_label: str = "GEN",
    quality: int = 88,
) -> Path:
    """Build a compact <=180KB 300% 4-panel micro-texture forensic JPEG for isolated Critic Subagent inspection.

    Panels: 1) Eye/Iris/Lashes, 2) Bangs/Shadow/Nose, 3) Cheek Hair Locks/Shadows, 4) Skin/Lips/Chin.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(ref_path) as ref_im, Image.open(gen_path) as gen_im:
        ref = ref_im.convert("RGB")
        gen = gen_im.convert("RGB")
        crops = [
            ("1. EYE / IRIS / LASHES", (0.26, 0.28, 0.50, 0.56)),
            ("2. BANGS / SHADOW / NOSE", (0.42, 0.05, 0.76, 0.58)),
            ("3. HAIR LOCKS / CHEEK", (0.04, 0.42, 0.48, 0.96)),
            ("4. SKIN / LIPS / CHIN", (0.42, 0.54, 0.78, 0.98)),
        ]
        tile_w, tile_h, pad, lbl_h = 300, 260, 10, 24
        cw = pad * 5 + tile_w * 4
        ch = pad * 3 + (lbl_h + tile_h) * 2
        canvas = Image.new("RGB", (cw, ch), (16, 18, 22))
        draw = ImageDraw.Draw(canvas)

        def _crop(im: Image.Image, box: tuple[float, float, float, float]) -> Image.Image:
            w, h = im.size
            return im.crop((int(w * box[0]), int(h * box[1]), int(w * box[2]), int(h * box[3]))).resize(
                (tile_w, tile_h), Image.Resampling.LANCZOS
            )

        for i, (title, box) in enumerate(crops):
            row, col_pair = i // 2, i % 2
            x_ref = pad + col_pair * (2 * tile_w + 2 * pad)
            x_gen = x_ref + tile_w + pad
            y = pad + row * (lbl_h + tile_h + pad)
            draw.text((x_ref, y + 3), f"{ref_label} | {title}", fill=(255, 220, 120))
            draw.text((x_gen, y + 3), f"{gen_label} | {title}", fill=(140, 230, 175))
            canvas.paste(_crop(ref, box), (x_ref, y + lbl_h))
            canvas.paste(_crop(gen, box), (x_gen, y + lbl_h))

        canvas.save(output_path, format="JPEG", quality=quality, optimize=True)
    return output_path


def _flatten_rgb(im: Image.Image, bg: tuple[int, int, int] = (38, 43, 54)) -> Image.Image:
    """Safely alpha-composite RGBA assets onto a neutral dark-slate backdrop to prevent RGB artifacts."""
    if im.mode == "RGBA":
        canvas = Image.new("RGBA", im.size, (*bg, 255))
        canvas.alpha_composite(im)
        return canvas.convert("RGB")
    return im.convert("RGB")


def compute_image_metrics(path: Path) -> dict:
    """Layer-1 zero-token quantitative pre-check: SHA256/MD5 deduplication, size, and 3-band RGB summary."""
    raw = path.read_bytes()
    with Image.open(path) as im:
        rgb = _flatten_rgb(im)
        w, h = rgb.size
        small = rgb.resize((90, 160), Image.Resampling.BILINEAR)
        px = list(small.get_flattened_data()) if hasattr(small, "get_flattened_data") else list(small.getdata())

        def _band_avg(y0: int, y1: int) -> list[float]:
            subset = px[y0 * 90 : y1 * 90]
            n = max(1, len(subset))
            return [round(sum(c[i] for c in subset) / n, 1) for i in range(3)]

        bands = {
            "top_rgb": _band_avg(0, 53),
            "mid_rgb": _band_avg(53, 107),
            "bottom_rgb": _band_avg(107, 160),
        }
    return {
        "path": str(path),
        "bytes": len(raw),
        "width": w,
        "height": h,
        "aspect": round(w / max(1, h), 4),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "md5": hashlib.md5(raw).hexdigest(),
        "rgb_bands": bands,
    }


def _fit_contain(im: Image.Image, box_w: int, box_h: int, bg: tuple[int, int, int] = (24, 27, 34)) -> Image.Image:
    """Resize preserving aspect ratio without cropping and center inside (box_w, box_h)."""
    scale = min(box_w / max(1, im.width), box_h / max(1, im.height))
    nw = max(1, int(round(im.width * scale)))
    nh = max(1, int(round(im.height * scale)))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    out = Image.new("RGB", (box_w, box_h), bg)
    out.paste(resized, ((box_w - nw) // 2, (box_h - nh) // 2))
    return out


def build_canon_ruler_board(
    official_path: Path,
    candidate_path: Path,
    v09_ref_path: Path,
    output_path: Path,
    *,
    official_label: str = "COL 1: OFFICIAL 3D CANON",
    candidate_label: str = "COL 2: CANDIDATE",
    v09_label: str = "v09 STYLE BENCHMARK",
    quality: int = 85,
) -> Path:
    """Build v4.1/v5.0 Step-4 compact <=180KB 3-column 1:1 yellow-ruler comparison JPEG for isolated A5 inspection.

    Col 1: Official head-to-toe 3D canon + 5 yellow horizontal rulers (6% / 22% / 45% / 70% / 94%).
    Col 2: Candidate canon card at identical height + matching 5 yellow rulers.
    Col 3: Stacked [v09 style benchmark] + [300% upper/face macro] + [300% lower/legs/shoes macro].
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    col_w, col_h = 360, 640
    pad, hdr_h = 12, 34
    cw = pad * 4 + col_w * 3
    ch = hdr_h + pad * 2 + col_h
    canvas = Image.new("RGB", (cw, ch), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)
    font_hdr = _load_font(15)
    font_sm = _load_font(12)

    with Image.open(official_path) as off_raw, Image.open(candidate_path) as cand_raw, Image.open(v09_ref_path) as v09_raw:
        off_im = _fit_contain(_flatten_rgb(off_raw), col_w, col_h)
        cand_rgb = _flatten_rgb(cand_raw)
        cand_im = _fit_contain(cand_rgb, col_w, col_h)
        v09_im = _flatten_rgb(v09_raw)

        x1 = pad
        x2 = pad * 2 + col_w
        x3 = pad * 3 + col_w * 2
        y0 = hdr_h + pad

        draw.text((x1, 8), _truncate(official_label, 38), fill=(255, 224, 110), font=font_hdr)
        draw.text((x2, 8), _truncate(candidate_label, 38), fill=(130, 235, 180), font=font_hdr)
        draw.text((x3, 8), "COL 3: v09 + 300% UPPER / LOWER", fill=(150, 210, 255), font=font_hdr)

        canvas.paste(off_im, (x1, y0))
        canvas.paste(cand_im, (x2, y0))

        # Draw 5 yellow horizontal proportion rulers across Col 1 and Col 2
        for pct in (6, 22, 45, 70, 94):
            ry = y0 + int(round(col_h * pct / 100.0))
            draw.line([(x1, ry), (x1 + col_w - 1, ry)], fill=(255, 228, 64), width=1)
            draw.line([(x2, ry), (x2 + col_w - 1, ry)], fill=(255, 228, 64), width=1)
            draw.rectangle([x1 + 2, ry - 13, x1 + 34, ry - 1], fill=(20, 22, 28))
            draw.text((x1 + 4, ry - 13), f"{pct}%", fill=(255, 230, 80), font=font_sm)
            draw.rectangle([x2 + 2, ry - 13, x2 + 34, ry - 1], fill=(20, 22, 28))
            draw.text((x2 + 4, ry - 13), f"{pct}%", fill=(255, 230, 80), font=font_sm)

        # Col 3: 3 stacked inspection tiles
        tile_gap = 8
        sub_lbl = 18
        tile_h = (col_h - tile_gap * 2 - sub_lbl * 3) // 3
        cw_c, ch_c = cand_rgb.size
        # Tight high-magnification crops matching ~1.8:1 tile aspect (minimal black side bars for true 300% inspection)
        upper_crop = cand_rgb.crop((int(cw_c * 0.22), int(ch_c * 0.08), int(cw_c * 0.78), int(ch_c * 0.30)))
        lower_crop = cand_rgb.crop((int(cw_c * 0.20), int(ch_c * 0.68), int(cw_c * 0.80), int(ch_c * 0.96)))

        tiles = [
            (v09_label, _fit_contain(v09_im, col_w, tile_h)),
            ("300% FACE / HAIR / EARS MACRO", _fit_contain(upper_crop, col_w, tile_h)),
            ("300% KNEES / SOCKS / BOOTS MACRO", _fit_contain(lower_crop, col_w, tile_h)),
        ]
        cy = y0
        for lbl, t_im in tiles:
            draw.rectangle([x3, cy, x3 + col_w, cy + sub_lbl], fill=(28, 32, 42))
            draw.text((x3 + 6, cy + 2), _truncate(lbl, 44), fill=(220, 232, 248), font=font_sm)
            canvas.paste(t_im, (x3, cy + sub_lbl))
            cy += sub_lbl + tile_h + tile_gap

        canvas.save(output_path, format="JPEG", quality=quality, optimize=True)
    return output_path


def audit_video_audio(video_path: Path, *, has_dialogue: bool = True) -> dict:
    """Lightweight FFmpeg audio probe for Phase 5/6: detect missing audio, dead silence, clipped tail, or leaked BGM."""
    info = probe_media(video_path)
    warnings: list[str] = []
    mean_db: Optional[float] = None
    max_db: Optional[float] = None
    speech_window: Optional[tuple[float, float]] = None

    if not info.has_audio:
        warnings.append("NO_AUDIO_STREAM: 视频缺少音轨")
    else:
        ffmpeg = find_binary("ffmpeg")
        proc = subprocess.run(
            [ffmpeg, "-i", str(video_path), "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        m_mean = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", proc.stderr)
        m_max = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", proc.stderr)
        if m_mean:
            mean_db = float(m_mean.group(1))
        if m_max:
            max_db = float(m_max.group(1))
        speech_window = detect_speech_window(video_path)

        if max_db is not None and max_db < -55.0:
            if has_dialogue:
                warnings.append(f"DEAD_SILENCE: 对白镜音轨近乎全静音 (max_volume={max_db:.1f} dB)")
        if has_dialogue and speech_window is not None:
            s_start, s_end = speech_window
            if s_end >= max(0.0, info.duration - 0.10):
                warnings.append(
                    f"DIALOGUE_TAIL_CLIP_RISK: 人声结束于 {s_end:.2f}s（总长 {info.duration:.2f}s），疑似尾字被截断"
                )
            if s_start <= 0.03:
                warnings.append(f"DIALOGUE_HEAD_TIGHT: 人声起音极早 ({s_start:.2f}s)，注意 trim_start 避免吞头字")
        if not has_dialogue and mean_db is not None and mean_db > -24.0:
            warnings.append(
                f"SUSPECTED_BGM_LEAK: 无台词镜头平均响度偏高 (mean={mean_db:.1f} dB)，请复查是否夹带非法原生 BGM"
            )

    return {
        "video": str(video_path),
        "duration": round(info.duration, 3),
        "has_audio": info.has_audio,
        "mean_volume_db": mean_db,
        "max_volume_db": max_db,
        "speech_window": list(speech_window) if speech_window else None,
        "warnings": warnings,
    }
