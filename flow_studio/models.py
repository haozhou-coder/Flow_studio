from __future__ import annotations

from pathlib import Path
from typing import Literal, Optional

import yaml
from pydantic import BaseModel, Field, model_validator


class VisualStyleConfig(BaseModel):
    art_style: str = Field(
        default=(
            "High-budget Wuthering Waves semi-lineless painterly 3D-NPR theatrical anime film frame, "
            "hair-thin (~0.5px) dissolving colored edges, luminous translucent cool porcelain skin, "
            "crystalline jewel-like eyes, refined breathable matte woven fabrics, sculptural directional "
            "cinematic lighting and crisp cool ambient shadows, shallow depth of field, filmic ACES color grading"
        )
    )
    aspect_ratio: Literal["16:9", "9:16"] = "16:9"
    negative_guidance: str = Field(
        default="no background music, no soundtrack, no subtitles, no watermark, no blurry face"
    )
    style_anchor_images: list[str] = Field(
        default_factory=list,
        description="Optional series-level cinematic lighting & rendering style anchor frames (protected ingredient slot)",
    )


class CharacterAsset(BaseModel):
    id: str
    name: str
    height_cm: Optional[int] = Field(
        default=None,
        ge=50,
        le=300,
        description="Canonical character height in cm for strict inter-character and furniture scale lock",
    )
    appearance: str = Field(description="Concise English appearance description for Flow prompts")
    asymmetry_lock: str = Field(
        default="",
        description="Strict left/right visual lock (hair clips, wrist bandages, badges) to prevent mirroring flaws",
    )
    canonical_cv: Optional[str] = Field(
        default=None,
        description="Official game voice actor reference for voice consistency (e.g. 王雅欣 / 马洋 / 朱婧)",
    )
    personality: str = Field(
        default="",
        description="Canonical personality & delivery anchor for directors and screenwriters",
    )
    acting_habits: str = Field(
        default="",
        description="Lead Actor Agent signature living micro-expressions & involuntary human habits (e.g. cheeky lip-lick/lip-bite, glancing eye-darts, sleeve-fidget, delayed indulgent half-smile)",
    )
    voice_style: str = Field(
        default="clear, expressive young Mandarin Chinese anime voice",
        description="Voice quality cue for Veo 3.1 / Omni native dialogue generation",
    )
    reference_images: list[str] = Field(
        default_factory=list,
        description="Relative or absolute paths to primary character Lookdev reference images (Flow Ingredients)",
    )
    face_reference_image: Optional[str] = Field(
        default=None,
        description="Optional dedicated macro close-up facial Lookdev anchor automatically prioritized on close_up shots",
    )


class SceneAngleAsset(BaseModel):
    id: str
    name: str = ""
    camera_axis: str = Field(
        default="",
        description="Fixed camera position & screen orientation (e.g. 'Window on SCREEN-LEFT, desk center, looking right')",
    )
    prompt: str = Field(
        default="",
        description="Empty-room establishing plate prompt (strictly ZERO characters) for 0-credit Nano Banana pre-generation",
    )
    image_path: Optional[str] = Field(
        default=None,
        description="Optional pre-existing clean empty-scene plate path relative to series.yaml",
    )


class SceneAsset(BaseModel):
    id: str
    name: str
    description: str = Field(description="Concise English environment & lighting description")
    spatial_topology: str = Field(
        default="",
        description="Room/door inside-outside topology and connecting hallway layout to prevent real-world logic flaws",
    )
    scale_anchors: str = Field(
        default="",
        description="Absolute physical furniture/door height anchors (e.g. door handle 100cm = Aemeath waist / Rover hip)",
    )
    lighting_rule: str = Field(
        default="",
        description="Unified whole-home renovation palette & natural lighting rule (e.g. daytime natural daylight only, ALL interior ceiling/cove lights OFF)",
    )
    reference_images: list[str] = Field(
        default_factory=list,
        description="Relative or absolute paths to scene reference images (Flow Ingredients)",
    )
    angles: dict[str, SceneAngleAsset] = Field(
        default_factory=dict,
        description="Optional multi-angle clean empty establishing plates (zero characters) for spatial lock",
    )


class FlowDefaults(BaseModel):
    flow_url: str = "https://flow.google.com"
    cdp_url: str = "http://127.0.0.1:9222"
    project_url: Optional[str] = Field(
        default=None,
        description="Optional existing Google Flow project URL to reuse (keeps Ingredients in one project)",
    )
    image_model: str = "Nano Banana 2.1"
    image_thinking: Literal["low", "medium", "high", "deep"] = "deep"
    video_model: str = "Omni 1.2 Flash"
    video_resolution: Literal["360p", "720p", "1080p"] = "720p"
    download_quality: Literal["720p", "1080p", "4k"] = "720p"
    aspect_ratio: Literal["16:9", "9:16"] = "16:9"
    outputs_per_prompt: int = Field(default=1, ge=1, le=4)
    generation_timeout_sec: int = Field(default=360, ge=30, le=900)
    cooldown_sec: float = Field(default=4.0, ge=0.0, le=60.0)


class SubtitleStyle(BaseModel):
    font_name: str = "Microsoft YaHei"
    font_size: int = 50
    bold: bool = True
    primary_color: str = "&H00FFFFFF"  # ASS BGR format: pure white
    outline_color: str = "&H00121212"  # Crisp near-black stroke
    back_color: str = "&H80000000"  # Subtle drop shadow
    outline: float = 2.6
    shadow: float = 1.0
    alignment: int = 2  # Bottom center
    margin_v: int = 148  # Sits cleanly just above the cinema bar on 1080p
    margin_l: int = 80
    margin_r: int = 80


class PostProductionConfig(BaseModel):
    width: int = 1920
    height: int = 1080
    fps: int = 30
    cinema_bars: bool = True
    cinema_aspect: float = Field(default=2.35, gt=1.0, le=3.0)
    bgm_path: Optional[str] = None
    bgm_volume_db: float = -16.5
    bgm_ducking: bool = True
    bgm_fade_in_sec: float = 0.4
    bgm_fade_out_sec: float = 1.5
    audio_crossfade_sec: float = 0.05
    audio_edge_fade_sec: float = 0.03
    normalize_dialogue: bool = True
    dialogue_target_lufs: float = -15.0
    burn_subtitles: bool = True
    auto_align_subtitles: bool = True
    subtitle_style: SubtitleStyle = Field(default_factory=SubtitleStyle)
    crf: int = Field(default=18, ge=12, le=30)
    preset: str = "medium"


class SeriesConfig(BaseModel):
    series_id: str
    title: str
    language: str = "zh-CN"
    visual_style: VisualStyleConfig = Field(default_factory=VisualStyleConfig)
    flow_defaults: FlowDefaults = Field(default_factory=FlowDefaults)
    characters: dict[str, CharacterAsset] = Field(default_factory=dict)
    scenes: dict[str, SceneAsset] = Field(default_factory=dict)
    post: PostProductionConfig = Field(default_factory=PostProductionConfig)

    @classmethod
    def from_yaml(cls, path: Path) -> "SeriesConfig":
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        return cls.model_validate(raw)


class DialogueLine(BaseModel):
    speaker: str = Field(description="Character id from series.yaml, or 'narrator'")
    text: str = Field(description="Spoken Chinese line (used for Veo 3.1 / Omni audio prompt + subtitles)")
    emotion: Optional[str] = Field(default=None, description="Acting delivery cue in English")
    start_offset: Optional[float] = Field(
        default=None,
        ge=0.0,
        description="Optional subtitle start time (sec) relative to trimmed shot start",
    )
    end_offset: Optional[float] = Field(
        default=None,
        ge=0.0,
        description="Optional subtitle end time (sec) relative to trimmed shot start",
    )


class ShotSpec(BaseModel):
    id: str
    title: str = ""
    act: Optional[str] = Field(default=None, description="Story act label for 120s multi-act tracking")
    scene: Optional[str] = None
    scene_angle: Optional[str] = Field(
        default=None,
        description="Key inside scene.angles to lock an empty establishing plate for this shot's camera angle",
    )
    shot_size: Literal["", "wide", "medium", "close_up", "detail"] = Field(
        default="",
        description="Framing scale for Camera Tree anti-contamination check (wide must not ref close_up)",
    )
    characters: list[str] = Field(default_factory=list)
    generation_mode: Literal[
        "frames_to_video",
        "ingredients_to_video",
        "text_to_video",
        "local_file",
    ] = "frames_to_video"

    # Spatial & continuity state locks
    blocking_axis: Optional[str] = Field(
        default=None,
        description="180-degree axis, screen-left/right character placement, eyeline direction, and posture lock",
    )
    prop_state: Optional[str] = Field(
        default=None,
        description="Canonical prop & posture continuity state entering and leaving this shot",
    )
    performance_notes: Optional[str] = Field(
        default=None,
        description="Lead Actor Agent living micro-expression & two-beat human micro-habit direction (keyframe & video)",
    )
    acceptance_criteria: list[str] = Field(
        default_factory=list,
        description="Checkable on-set acceptance items verified before Director calls CUT / PASS",
    )
    continuity_refs: list[str] = Field(
        default_factory=list,
        description="Earlier shot IDs whose approved keyframes are attached as visual continuity anchors",
    )

    # Keyframe & Ingredients controls
    keyframe_prompt: Optional[str] = Field(
        default=None,
        description="English prompt for Nano Banana start keyframe (if start_frame is not set)",
    )
    end_keyframe_prompt: Optional[str] = Field(
        default=None,
        description="Optional English prompt for Nano Banana end keyframe (Start+End frame interpolation)",
    )
    start_frame: Optional[str] = Field(
        default=None,
        description="Explicit local image path for Start Frame (skips Nano Banana generation)",
    )
    end_frame: Optional[str] = Field(
        default=None,
        description="Explicit local image path for End Frame",
    )
    chain_from_prev_last_frame: bool = Field(
        default=False,
        description="Extract previous shot's exact trimmed cut frame via FFmpeg and use it as this shot's Start Frame",
    )
    chain_from_shot: Optional[str] = Field(
        default=None,
        description="Optional specific earlier shot ID to extract cut frame (or keyframe fallback) as Start Frame",
    )
    chain_frame_mode: Literal["trimmed_cut", "raw_end"] = Field(
        default="trimmed_cut",
        description="Use previous shot's exact editorial cut point (recommended) or raw video tail",
    )
    extra_ingredients: list[str] = Field(
        default_factory=list,
        description="Additional prop/style image paths to attach as Ingredients",
    )
    pose_ref: Optional[str] = Field(
        default=None,
        description="Dedicated sanitized pose guide image (charadb blue_sketch/skeleton or 3D depth map), always bound to the LAST ingredient slot",
    )
    pose_tags: Optional[str] = Field(
        default=None,
        description="Structured English posture tags (e.g. 'standing, crossed arms, from side, profile') merged cleanly into keyframe_prompt",
    )
    pose_mode: Literal["auto", "blue_sketch", "skeleton", "depth"] = Field(
        default="auto",
        description="Pose guide modality for explicit image-role isolation prompts",
    )

    # Video prompt & native Veo 3.1 / Omni audio controls
    video_prompt: str = Field(
        default="",
        description="English camera, motion, expression, and pacing prompt for Veo 3.1 / Omni",
    )
    sfx_prompt: Optional[str] = Field(
        default=None,
        description="Diegetic sound effects cue for native audio (no music!)",
    )
    dialogue: list[DialogueLine] = Field(default_factory=list)

    # Local override (for testing or reusing an existing clip)
    local_video: Optional[str] = None

    # Editorial timing, transitions & audio mixing
    trim_start: float = Field(default=0.0, ge=0.0)
    trim_end: Optional[float] = Field(default=None, gt=0.0)
    target_duration: Optional[float] = Field(
        default=None,
        gt=0.1,
        description="Target trimmed duration in seconds (used when trim_end is omitted)",
    )
    speed: float = Field(default=1.0, gt=0.25, le=4.0)
    audio_gain_db: float = 0.0
    mute_native_audio: bool = False
    transition_in: Literal["cut", "fade_black", "dissolve"] = "cut"
    transition_duration: float = Field(default=0.35, ge=0.0, le=2.0)
    video_model_override: Optional[str] = None
    image_model_override: Optional[str] = None
    download_quality_override: Optional[Literal["720p", "1080p", "4k"]] = None

    @model_validator(mode="after")
    def _validate_trim(self) -> "ShotSpec":
        if self.trim_end is not None and self.trim_end <= self.trim_start:
            raise ValueError(f"Shot {self.id}: trim_end ({self.trim_end}) must be > trim_start ({self.trim_start})")
        return self


class EpisodeStoryboard(BaseModel):
    episode_id: str
    title: str
    series_config: str = Field(description="Path to series.yaml relative to this episode file")
    logline: Optional[str] = None
    hook_note: Optional[str] = None
    target_duration_sec: int = Field(default=120, ge=5, le=600)
    continuity_rules: list[str] = Field(
        default_factory=list,
        description="Episode-wide continuity invariants enforced across all shots",
    )
    crew_notes: dict[str, str] = Field(
        default_factory=dict,
        description="Optional director / screenwriter / cinematographer sign-off notes",
    )
    bgm_path: Optional[str] = Field(default=None, description="Episode-specific BGM override")
    aspect_ratio: Optional[Literal["16:9", "9:16"]] = Field(
        default=None,
        description="Optional episode-level native aspect ratio override ('16:9' or '9:16')",
    )
    project_url: Optional[str] = Field(
        default=None, description="Optional Google Flow project URL override"
    )
    post_override: Optional[dict] = None
    shots: list[ShotSpec] = Field(min_length=1)

    @classmethod
    def from_yaml(cls, path: Path) -> "EpisodeStoryboard":
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        return cls.model_validate(raw)


class TakeReviewRecord(BaseModel):
    take_no: int = Field(ge=1)
    a5_verdict: Literal["PASS", "NG"] = "NG"
    a5_score: Optional[float] = None
    a6_verdict: Literal["CUT_PASS", "NG", "TRIM_AVOID", "POST_FIX", "DEFER_P0"] = "NG"
    changed_variables: list[str] = Field(default_factory=list)
    notes: str = ""
    timestamp: str = ""


class ShotRunRecord(BaseModel):
    shot_id: str
    keyframe_path: Optional[str] = None
    keyframe_asset_label: Optional[str] = None
    end_keyframe_path: Optional[str] = None
    end_keyframe_asset_label: Optional[str] = None
    raw_video_path: Optional[str] = None
    download_quality_used: Optional[str] = None
    compiled_keyframe_prompt: Optional[str] = None
    compiled_video_prompt: Optional[str] = None
    status: Literal["pending", "keyframe_done", "video_done", "failed"] = "pending"
    error: Optional[str] = None
    attempts: int = 0
    take_reviews: list[TakeReviewRecord] = Field(default_factory=list)


class EpisodeRunState(BaseModel):
    episode_id: str
    crew_stage: str = "stage_0_init"
    gates: dict[str, bool] = Field(default_factory=dict)
    flow_project_url: Optional[str] = None
    scene_plates: dict[str, str] = Field(
        default_factory=dict,
        description="Map of '<scene_id>:<angle_id>' -> generated empty scene plate PNG path",
    )
    shots: dict[str, ShotRunRecord] = Field(default_factory=dict)
    final_output_path: Optional[str] = None

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.model_dump_json(indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: Path, episode_id: str) -> "EpisodeRunState":
        if path.exists():
            return cls.model_validate_json(path.read_text(encoding="utf-8"))
        return cls(episode_id=episode_id)
