from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Optional

import httpx
import yaml

from flow_studio.models import EpisodeStoryboard, SceneAngleAsset, SceneAsset, SeriesConfig, ShotSpec


def compile_plate_prompt(
    series: SeriesConfig,
    scene: SceneAsset,
    angle: SceneAngleAsset,
    *,
    aspect_ratio: Optional[str] = None,
) -> str:
    """Compile a character-free empty establishing plate prompt for Nano Banana (0 credits)."""
    effective_ar = aspect_ratio or series.flow_defaults.aspect_ratio
    parts: list[str] = [
        "Strictly match the exact 3D-NPR game-cutscene architectural rendering quality, lighting contrast, "
        "and muted filmic color grading of the series style. EMPTY BACKGROUND ESTABLISHING PLATE ONLY: "
        "strictly ZERO people, ZERO characters, ZERO silhouettes, ZERO faces anywhere in the frame.",
        series.visual_style.art_style.strip(),
        f"Location: {scene.description.strip()}.",
    ]
    if scene.spatial_topology.strip():
        parts.append(f"Architectural topology: {scene.spatial_topology.strip()}.")
    if scene.scale_anchors.strip():
        parts.append(f"Architectural scale proportions: {scene.scale_anchors.strip()}.")
    if scene.lighting_rule.strip():
        parts.append(f"Unified renovation style & lighting lock: {scene.lighting_rule.strip()}.")
    if angle.camera_axis.strip():
        parts.append(f"Fixed camera axis and spatial layout: {angle.camera_axis.strip()}.")
    if angle.prompt.strip():
        parts.append(f"Framing details: {angle.prompt.strip()}.")
    if effective_ar == "9:16":
        parts.append(
            "Native 9:16 vertical portrait background plate with intimate tight lens framing and soft "
            "architectural depth of field (NO empty cavernous walls). Clean geometry, no people, no text, no UI, no watermarks."
        )
    else:
        parts.append(
            "Cinematic 16:9 widescreen framing with balanced vertical headroom for 2.05:1 cinema letterbox. "
            "Clean architectural geometry, stable furniture placement, no people, no text, no UI, no watermarks."
        )
    return " ".join(p.strip() for p in parts if p and p.strip())


def _format_character_block(
    series: SeriesConfig,
    char_ids: list[str],
    *,
    include_acting: bool = False,
    compact_when_lookdev: bool = False,
) -> str:
    char_descs = []
    for cid in char_ids:
        if cid in series.characters:
            c = series.characters[cid]
            ht = f", height {c.height_cm}cm" if c.height_cm else ""
            lock = f" [STRICT LEFT/RIGHT LOCK: {c.asymmetry_lock.strip()}]" if c.asymmetry_lock.strip() else ""
            act = f" [LIVING ACTING HABITS: {c.acting_habits.strip()}]" if (include_acting and c.acting_habits.strip()) else ""
            has_lookdev = any("lookdev" in r for r in c.reference_images)
            if compact_when_lookdev and has_lookdev:
                char_descs.append(f"{c.name} (match attached Lookdev hero anchor{ht}{lock}{act})")
            else:
                char_descs.append(f"{c.name} ({c.appearance.strip()}{ht}{lock}{act})")
    return "Characters: " + "; ".join(char_descs) + "." if char_descs else ""


def _format_scale_lock(series: SeriesConfig, shot: ShotSpec, *, compact: bool = False) -> str:
    notes: list[str] = []
    if shot.scene and shot.scene in series.scenes:
        sc = series.scenes[shot.scene]
        if not compact and sc.spatial_topology.strip():
            notes.append(f"Topology: {sc.spatial_topology.strip()}")
        if sc.scale_anchors.strip():
            notes.append(f"Scale: {sc.scale_anchors.strip()}")
        if sc.lighting_rule.strip():
            notes.append(f"Lighting: {sc.lighting_rule.strip()}")
    tall_chars = [
        series.characters[cid]
        for cid in shot.characters
        if cid in series.characters and series.characters[cid].height_cm
    ]
    if len(tall_chars) >= 2:
        ordered = sorted(tall_chars, key=lambda c: c.height_cm or 0, reverse=True)
        hi, lo = ordered[0], ordered[-1]
        diff = (hi.height_cm or 0) - (lo.height_cm or 0)
        if diff >= 8:
            notes.append(
                f"Height ratio lock: {hi.name} ({hi.height_cm}cm) is ~{diff}cm taller than {lo.name} ({lo.height_cm}cm), "
                f"so when both stand upright on the same floor plane {lo.name}'s head crown reaches around {hi.name}'s eye/eyebrow level "
                f"(natural ~half-head difference, NEVER shrink {lo.name} below shoulder height)"
            )
        elif diff <= 4:
            notes.append(
                f"Height ratio lock: {hi.name} ({hi.height_cm}cm) and {lo.name} ({lo.height_cm}cm) are nearly identical height"
            )
    return "Physical scale & lighting lock: " + " | ".join(notes) + "." if notes else ""


def compile_keyframe_prompt(
    series: SeriesConfig,
    shot: ShotSpec,
    *,
    is_end_frame: bool = False,
    has_continuity_ref: bool = False,
    has_empty_plate: bool = False,
    has_costume_ref: bool = False,
    has_pose_ref: bool = False,
    pose_image_index: Optional[int] = None,
    pose_mode: str = "auto",
    aspect_ratio: Optional[str] = None,
) -> str:
    """Compile a concise, high-signal semi-lineless painterly 3D-NPR prompt for Nano Banana inside Google Flow."""
    effective_ar = aspect_ratio or series.flow_defaults.aspect_ratio
    raw_prompt = shot.end_keyframe_prompt if is_end_frame else shot.keyframe_prompt
    if not raw_prompt:
        raw_prompt = shot.video_prompt

    parts: list[str] = []
    anchor_notes: list[str] = [
        "HIGH-BUDGET WUTHERING WAVES SEMI-LINELESS PAINTERLY 3D-NPR ANIME MOVIE FRAME (theatrical cutscene "
        "key-art standard): render with hair-thin (~0.5px) dissolving colored edges (NEVER thick black cartoon "
        "outlines or flat TV cel shading), matching the exact luminous translucent porcelain skin, deep burgundy-to-"
        "molten-gold crystalline eyes with razor-sharp orange-rimmed starlight pupils, painterly crimson-maroon "
        "feathered lashes, gossamer-thin hairline lips with tiny pinpoint glints, and tactile matte woven fabrics "
        "of the attached Lookdev hero stills; unify characters organically into the room's sculptural directional "
        "light and crisp cool ambient shadows with subtle warm subsurface shadow edges and optical iris bloom."
    ]
    if has_costume_ref:
        anchor_notes.append(
            "Transfer garment tailoring cleanly into physically based matte woven cloth shaders with real knit/twill "
            "weave texture and soft backlit fiber fuzz, matching the character's Lookdev lighting and face."
        )
    if has_pose_ref or pose_image_index is not None:
        slot_label = f"Image #{pose_image_index}" if pose_image_index else "the LAST attached pose guide image"
        effective_pose_mode = pose_mode if pose_mode != "auto" else (shot.pose_mode or "blue_sketch")
        if effective_pose_mode == "depth":
            anchor_notes.append(
                f"EXPLICIT IMAGE-ROLE ISOLATION: Image #1 defines 100% of character identity, face, hair, official "
                f"costume, left/right asymmetrical accessories, and semi-lineless painterly 3D-NPR style. {slot_label} "
                f"is a 3D depth mannequin posture guide ONLY: adopt ONLY its torso tilt, shoulder angle, limb geometry, "
                f"and camera perspective onto the fully dressed character from Image #1 — NEVER copy grey mannequin "
                f"surfaces or override props."
            )
        else:
            anchor_notes.append(
                f"EXPLICIT IMAGE-ROLE ISOLATION: Image #1 defines 100% of character identity, face, hairstyle, "
                f"official costume, left/right asymmetrical accessories, slender Kuro proportions, and semi-lineless "
                f"painterly 3D-NPR rendering style. {slot_label} is STRICTLY a de-identified skeletal posture sketch "
                f"ONLY: transfer ONLY limb angles, torso twist, arm/hand posture, head tilt, and weight shift onto "
                f"the character from Image #1; COMPLETELY DISCARD any sketch face, short hair, loose sportswear, "
                f"sneakers, flat background, or 2D lineart style from {slot_label}."
            )
    if has_empty_plate:
        anchor_notes.append(
            "Preserve the exact room architecture, cool mist-grey palette, dark wood table/door materials, and "
            "directional window/doorway sunlight from the attached empty scene plate; wrap the characters' hair, "
            "shoulders, and matte woven sleeves in that exact room light and shadow contrast."
        )
    if has_continuity_ref:
        anchor_notes.append(
            "Maintain strict shot-to-shot continuity with the attached prior-shot keyframe (identity, knit/wool "
            "outfits, hair accessories, props, lighting temperature); NEVER mirror left-to-right."
        )
    parts.append(" ".join(anchor_notes))
    parts.append(series.visual_style.art_style.strip())

    # Avoid bloating the prompt with 3-4x duplicated room paragraphs when an empty plate already locks geometry
    if shot.scene and shot.scene in series.scenes:
        scene = series.scenes[shot.scene]
        if has_empty_plate:
            if shot.scene_angle and shot.scene_angle in scene.angles and scene.angles[shot.scene_angle].camera_axis.strip():
                parts.append(f"Camera axis: {scene.angles[shot.scene_angle].camera_axis.strip()}.")
        else:
            setting_text = scene.description.strip()
            if shot.scene_angle and shot.scene_angle in scene.angles and scene.angles[shot.scene_angle].camera_axis.strip():
                setting_text += f" | Camera axis: {scene.angles[shot.scene_angle].camera_axis.strip()}"
            parts.append(f"Setting: {setting_text}.")

    if shot.characters:
        char_block = _format_character_block(
            series,
            shot.characters,
            include_acting=False,
            compact_when_lookdev=(len(raw_prompt.strip()) >= 1200),
        )
        if char_block:
            parts.append(char_block)

    scale_lock = _format_scale_lock(series, shot, compact=has_empty_plate)
    if scale_lock:
        parts.append(scale_lock)

    # Include blocking_axis only when raw_prompt is brief, avoiding 1000+ char verbatim duplication
    if shot.blocking_axis and len(raw_prompt.strip()) < 650:
        parts.append(f"180-degree blocking and eyeline lock: {shot.blocking_axis.strip()}.")

    if shot.prop_state:
        parts.append(f"Prop state: {shot.prop_state.strip()}.")

    if shot.performance_notes:
        parts.append(f"Lead Actor living micro-expression direction: {shot.performance_notes.strip()}.")

    if shot.pose_tags:
        parts.append(f"Body posture & camera angle cue: {shot.pose_tags.strip()}.")

    frame_role = "End-of-shot keyframe composition" if is_end_frame else "Shot composition"
    parts.append(f"{frame_role}: {raw_prompt.strip()}.")
    if effective_ar == "9:16":
        parts.append(
            "Native 9:16 vertical cinema framing (50mm-85mm anamorphic shallow depth of field) prioritizing vivid "
            "living micro-expressions, crystalline eyes, and tactile matte fabric detail; keep faces/heads inside "
            "y=12%-68% and keep bottom 20% clean for subtitles. Clean cinema frame, no text, no subtitles, no UI, no watermarks."
        )
    else:
        parts.append(
            "Cinematic 16:9 widescreen framing with balanced vertical headroom for 2.05:1 cinema letterbox. "
            "Clean cinema frame, no text, no subtitles, no UI overlays, no watermarks."
        )
    return " ".join(p.strip() for p in parts if p and p.strip())


def compile_video_prompt(series: SeriesConfig, shot: ShotSpec) -> str:
    """Compile a Veo 3.1 / Omni prompt with strict visual continuity, living actor micro-habits, and clean native Mandarin audio (no BGM)."""
    parts: list[str] = []
    parts.append(series.visual_style.art_style.strip())

    if shot.scene and shot.scene in series.scenes:
        scene = series.scenes[shot.scene]
        setting_text = scene.description.strip()
        if shot.scene_angle and shot.scene_angle in scene.angles:
            ang = scene.angles[shot.scene_angle]
            if ang.camera_axis.strip():
                setting_text += f" | Camera axis: {ang.camera_axis.strip()}"
        parts.append(f"Setting: {setting_text}.")

    if shot.characters:
        char_block = _format_character_block(series, shot.characters, include_acting=True)
        if char_block:
            parts.append(char_block)

    if shot.blocking_axis:
        parts.append(f"Spatial blocking lock: {shot.blocking_axis.strip()}.")

    if shot.prop_state:
        parts.append(f"Prop and posture continuity: {shot.prop_state.strip()}.")

    if shot.performance_notes:
        parts.append(f"Lead Actor living performance & micro-habits: {shot.performance_notes.strip()}.")

    if shot.video_prompt:
        parts.append(f"Action and camera: {shot.video_prompt.strip()}.")

    parts.append(
        "Continuity & living acting lock: strictly preserve facial identity, tactile matte knit/wool garments, "
        "exact left/right hairpins and wrist-wrap orientation, directional morning lighting, and room layout from "
        "the starting frame throughout the clip; animate with authentic, breathing human micro-reactions (natural "
        "blinks, subtle eye-darts, gentle lip/breath shifts, zero stiff doll freezes or sudden morphing)."
    )

    # Audio directives for native Mandarin audio (no BGM!)
    audio_parts: list[str] = []
    if shot.mute_native_audio:
        audio_parts.append("Subtle quiet room ambience only, no dialogue, no background music.")
    else:
        if shot.dialogue:
            spoken_chunks = []
            for line in shot.dialogue:
                char = series.characters.get(line.speaker)
                speaker_label = char.name if char else line.speaker
                voice_cue = char.voice_style.strip() if char else "natural Mandarin Chinese voice"
                emotion_part = f", {line.emotion.strip()}" if line.emotion else ""
                spoken_chunks.append(
                    f'{speaker_label} ({voice_cue}{emotion_part}) speaks clearly in Mandarin Chinese: "{line.text.strip()}"'
                )
            audio_parts.append("Spoken dialogue: " + " Then ".join(spoken_chunks) + ".")
        if shot.sfx_prompt:
            audio_parts.append(f"Sound effects: {shot.sfx_prompt.strip()}.")
        audio_parts.append(
            "Clean close-mic studio anime voice recording matching consistent character timbre, "
            "natural lip-sync, strictly no background music, no soundtrack, no singing."
        )

    parts.append("Audio: " + " ".join(audio_parts))
    if series.visual_style.negative_guidance:
        parts.append(f"Constraints: {series.visual_style.negative_guidance.strip()}.")

    return " ".join(p.strip() for p in parts if p and p.strip())


def load_env_file(env_path: Optional[Path]) -> dict[str, str]:
    """Load simple KEY=VALUE pairs from a .env file without extra dependencies."""
    values: dict[str, str] = {}
    if not env_path or not env_path.exists():
        return values
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        values[key.strip()] = val.strip().strip('"').strip("'")
    return values


def _build_storyboard_system_prompt(series: SeriesConfig, target_duration_sec: int, shot_count: int) -> str:
    chars_yaml = yaml.safe_dump(
        {k: v.model_dump(exclude_none=True) for k, v in series.characters.items()},
        allow_unicode=True,
        sort_keys=False,
    )
    scenes_yaml = yaml.safe_dump(
        {k: v.model_dump(exclude_none=True) for k, v in series.scenes.items()},
        allow_unicode=True,
        sort_keys=False,
    )
    return f"""你是顶级二次元漫剧导演兼编剧（专精 120 秒电影感连续剧情 AI 漫剧，对标高完成度鸣潮 3D-NPR 过场演出）。
请严格输出一份合法的 YAML（不要包含 ```yaml 代码块标记以外的多余解释），字段必须完全符合以下 schema。

【系列设定】
标题：{series.title}
角色表：
{chars_yaml}
场景表：
{scenes_yaml}

【120 秒连续漫剧制作铁律（零穿帮红线）】
1. 全片目标时长约 {target_duration_sec} 秒，总镜头数约 {shot_count} 个（单镜成片 3.5~5.5 秒，节奏自然连贯、不碎切、无废话）。
2. 四幕连续剧情结构：
   - 第1幕（0~25s）：强钩子开场 + 立住人物状态与场景空间（含至少 1 个建立空间关系的全景/中景）
   - 第2幕（25~65s）：冲突/笑点升级 + 完整动作/空间转场（禁止无过渡瞬移！换场景须用 `transition_in: "fade_black"` 或过门动作镜）
   - 第3幕（65~95s）：剧情反转 / 情绪高潮 / 道具或伏笔回收
   - 第4幕（95~120s）：余韵收束 / 高甜或爆笑尾声 + 下集留钩
3. 空间与人物防穿帮铁律：
   - 每个镜头必须填写 `blocking_axis`（明确 180° 轴线、人物在 SCREEN-LEFT 还是 SCREEN-RIGHT、视线朝向、坐/站体态）。
   - 每个镜头必须填写 `prop_state`（明确当前手上道具、桌面物品及姿势状态，确保上下镜逻辑闭合）。
   - 同场景后续镜头必须通过 `continuity_refs: ["<本场锚点镜头ID>"]` 继承同场视觉锚点，防止背景/光照/服化道漂移。
   - 若场景配置了 `angles`，必须指定 `scene_angle`（挂载无人空景底图）。
   - 连续动作的紧邻镜头设置 `chain_from_prev_last_frame: true`（系统将精确截取上镜裁切点尾帧作为下镜首帧），或配合 `end_keyframe_prompt` 实现首尾双帧插值。
   - 禁止在未交代起身/移动的情况下让角色从坐姿跳切到站姿！
4. 配音与 Prompt 规范：
   - `keyframe_prompt` 与 `video_prompt` 全部用精准的英文电影分镜语言编写。
   - `dialogue.text` 用极度贴合原版人设口吻的中文口语台词（单句控制在 6~16 字，清晰利落便于原生配音口型）。
   - 严禁在 `sfx_prompt` 或 `video_prompt` 中要求 BGM/音乐（后期统一铺连贯 BGM）。

【输出 YAML Schema】
episode_id: "ep01_campus"
title: "剧集标题"
series_config: "../series.yaml"
logline: "一句话完整故事梗概"
hook_note: "核心爽点/笑点/情绪高潮说明"
target_duration_sec: {target_duration_sec}
continuity_rules:
  - "角色外观左右细节不可镜像"
  - "同场景严格遵守 180° 轴线与道具守恒"
shots:
  - id: "s01"
    act: "Act 1: 开场立局"
    title: "中文镜头简介"
    scene: "<scene_id>"
    scene_angle: "<angle_id>"
    characters: ["<char_id>"]
    generation_mode: "frames_to_video"
    blocking_axis: "180-degree axis lock: ..."
    prop_state: "..."
    continuity_refs: []
    chain_from_prev_last_frame: false
    transition_in: "cut"
    keyframe_prompt: "English static keyframe composition..."
    video_prompt: "English motion, acting, camera movement..."
    sfx_prompt: "Subtle diegetic SFX in English (no music)"
    dialogue:
      - speaker: "<char_id>"
        text: "中文台词"
        emotion: "acting emotion in English"
    trim_start: 0.2
    target_duration: 4.5
    mute_native_audio: false
"""


def _extract_yaml_block(text: str) -> str:
    match = re.search(r"```(?:ya?ml)?\s*\n(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return text.strip()


def generate_episode_storyboard(
    series_path: Path,
    *,
    episode_id: str,
    premise: str,
    target_duration_sec: int = 120,
    shot_count: int = 26,
    env_file: Optional[Path] = None,
    output_path: Optional[Path] = None,
) -> EpisodeStoryboard:
    """Call Gemini or an OpenAI-compatible LLM API to generate a validated EpisodeStoryboard YAML."""
    series = SeriesConfig.from_yaml(series_path)
    env = {**os.environ, **load_env_file(env_file)}

    provider = env.get("LLM_PROVIDER", "gemini").strip().lower()
    proxy = env.get("HTTPS_PROXY") or env.get("HTTP_PROXY") or None
    system_prompt = _build_storyboard_system_prompt(series, target_duration_sec, shot_count)
    user_prompt = (
        f"请创作本集 {target_duration_sec} 秒连续分镜剧本：\n"
        f"- episode_id: {episode_id}\n"
        f"- 核心剧情与主题：{premise}\n"
        f"- series_config 字段请写为: \"../series.yaml\"\n"
        f"请直接输出完整 YAML。"
    )

    client_kwargs: dict = {"timeout": 180.0}
    if proxy:
        client_kwargs["proxy"] = proxy

    with httpx.Client(**client_kwargs) as client:
        if provider == "gemini":
            api_key = env.get("GEMINI_API_KEY") or env.get("LLM_API_KEY")
            if not api_key:
                raise RuntimeError(
                    "未检测到 GEMINI_API_KEY（或 LLM_API_KEY）。请复制 config/llm.example.env 为 .env 并填入 Key，"
                    "或直接由剧组编剧/导演 Agent 产出分镜 YAML。"
                )
            model = env.get("GEMINI_MODEL") or env.get("LLM_MODEL") or "gemini-2.5-pro"
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
            resp = client.post(
                url,
                params={"key": api_key},
                json={
                    "systemInstruction": {"parts": [{"text": system_prompt}]},
                    "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                    "generationConfig": {"temperature": 0.7},
                },
            )
            resp.raise_for_status()
            data = resp.json()
            raw_text = data["candidates"][0]["content"]["parts"][0]["text"]
        else:
            api_key = env.get("LLM_API_KEY") or env.get("OPENAI_API_KEY")
            if not api_key:
                raise RuntimeError(
                    "未检测到 LLM_API_KEY（或 OPENAI_API_KEY）。请配置 .env 后重试。"
                )
            base_url = (env.get("LLM_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
            model = env.get("LLM_MODEL") or "gpt-4.1"
            resp = client.post(
                f"{base_url}/chat/completions",
                headers={"Authorization": f"Bearer {api_key}"},
                json={
                    "model": model,
                    "temperature": 0.7,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                },
            )
            resp.raise_for_status()
            data = resp.json()
            raw_text = data["choices"][0]["message"]["content"]

    yaml_text = _extract_yaml_block(raw_text)
    parsed = yaml.safe_load(yaml_text)
    storyboard = EpisodeStoryboard.model_validate(parsed)

    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        dumped = yaml.safe_dump(
            json.loads(storyboard.model_dump_json(exclude_none=True)),
            allow_unicode=True,
            sort_keys=False,
        )
        output_path.write_text(dumped, encoding="utf-8")

    return storyboard
