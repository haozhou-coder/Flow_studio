from __future__ import annotations

from pathlib import Path

import pytest
from PIL import Image

from flow_studio.media.composer import compose_episode, compute_editorial_cut_end
from flow_studio.media.ffmpeg_utils import (
    detect_crop_box,
    extract_frame_at,
    extract_last_frame,
    extract_reference_frames,
    find_binary,
    probe_media,
    run_ffmpeg,
)
from flow_studio.media.pose import is_sanitized_pose_path, sanitize_charadb_pose
from flow_studio.media.qc import (
    audit_video_audio,
    build_canon_ruler_board,
    build_forensic_comparison,
    build_keyframe_contact_sheets,
    compute_image_metrics,
    validate_storyboard_continuity,
)
from flow_studio.media.subtitles import build_subtitle_events, write_ass_file, write_srt_file
from flow_studio.models import (
    DialogueLine,
    EpisodeRunState,
    EpisodeStoryboard,
    PostProductionConfig,
    SeriesConfig,
    ShotRunRecord,
    ShotSpec,
)
from flow_studio.pipeline import collect_shot_ingredients
from flow_studio.script_gen import compile_keyframe_prompt, compile_plate_prompt, compile_video_prompt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REF_VIDEO = PROJECT_ROOT / "Day 2｜爱弥斯被禁一起睡一周发生的变化 鸣潮 ai动画 爱弥斯 恋爱 甜.mp4"
DEMO_SERIES = PROJECT_ROOT / "templates" / "wuwa_aemeath_demo" / "series.yaml"
DEMO_EPISODE = PROJECT_ROOT / "templates" / "wuwa_aemeath_demo" / "episodes" / "day03_demo.yaml"


def test_demo_yaml_and_prompt_compilation() -> None:
    series = SeriesConfig.from_yaml(DEMO_SERIES)
    ep = EpisodeStoryboard.from_yaml(DEMO_EPISODE)
    assert ep.episode_id == "day03_demo"
    assert len(ep.shots) == 10
    assert "aemeath_school" in series.characters
    assert "rover_school" in series.characters
    assert "academy_classroom" in series.scenes

    kf_prompt = compile_keyframe_prompt(series, ep.shots[0], has_empty_plate=True, has_continuity_ref=True)
    assert "Wuthering Waves" in kf_prompt
    assert "3D-NPR" in kf_prompt
    assert "爱弥斯" in kf_prompt
    assert "STRICT LEFT/RIGHT LOCK" in kf_prompt
    assert "NEVER mirror" in kf_prompt
    assert "2.05:1" in kf_prompt

    vid_prompt = compile_video_prompt(series, ep.shots[0])
    assert "Mandarin Chinese" in vid_prompt
    assert "Wang Yaxin" in vid_prompt
    assert "哼哼，今晚你锁门也没用啦" in vid_prompt
    assert "strictly no background music" in vid_prompt

    classroom = series.scenes["academy_classroom"]
    plate_prompt = compile_plate_prompt(series, classroom, classroom.angles["master_wide"])
    assert "ZERO people" in plate_prompt
    assert "SCREEN-LEFT" in plate_prompt


def test_continuity_audit_and_contact_sheet(tmp_path: Path) -> None:
    series = SeriesConfig.from_yaml(DEMO_SERIES)
    series_dir = DEMO_SERIES.parent

    # Create a valid 2-shot mini storyboard with full anti-flaw continuity fields
    ep = EpisodeStoryboard(
        episode_id="ep_qc_test",
        title="连续性单元测试",
        series_config="../series.yaml",
        target_duration_sec=10,
        shots=[
            ShotSpec(
                id="s01",
                act="Act 1",
                title="教室开场",
                scene="academy_classroom",
                scene_angle="master_wide",
                characters=["aemeath_school", "rover_school"],
                blocking_axis="Aemeath SCREEN-LEFT facing RIGHT, Rover SCREEN-RIGHT facing LEFT",
                prop_state="Both seated at window desks",
                keyframe_prompt="Wide shot of classroom",
                video_prompt="Gentle camera push in",
                dialogue=[DialogueLine(speaker="aemeath_school", text="漂泊者，快看窗外！")],
                target_duration=5.0,
            ),
            ShotSpec(
                id="s02",
                act="Act 1",
                title="教室续镜",
                scene="academy_classroom",
                scene_angle="window_seats",
                characters=["rover_school"],
                blocking_axis="Rover SCREEN-RIGHT facing LEFT toward Aemeath",
                prop_state="Rover stays seated",
                continuity_refs=["s01"],
                chain_from_prev_last_frame=True,
                keyframe_prompt="Medium close-up of Rover",
                video_prompt="Rover turns calmly",
                dialogue=[DialogueLine(speaker="rover_school", text="又在打什么主意？")],
                target_duration=5.0,
            ),
        ],
    )
    findings = validate_storyboard_continuity(series, ep, series_dir, tmp_path)
    errors = [f for f in findings if f.severity == "error"]
    assert not errors

    # Verify continuity_refs + empty plate collection
    plate_img = tmp_path / "plate.png"
    kf1_img = tmp_path / "s01.png"
    kf2_img = tmp_path / "s02.png"
    for p, col in ((plate_img, (40, 60, 90)), (kf1_img, (180, 120, 140)), (kf2_img, (90, 130, 170))):
        Image.new("RGB", (320, 180), col).save(p)

    state = EpisodeRunState(
        episode_id="ep_qc_test",
        scene_plates={"academy_classroom:window_seats": str(plate_img)},
        shots={
            "s01": ShotRunRecord(shot_id="s01", keyframe_path=str(kf1_img), status="keyframe_done"),
            "s02": ShotRunRecord(shot_id="s02", keyframe_path=str(kf2_img), status="keyframe_done"),
        },
    )
    ingredients, has_plate, has_cont = collect_shot_ingredients(series, series_dir, ep.shots[1], tmp_path, state=state)
    assert has_plate is True
    assert has_cont is True
    assert plate_img in ingredients
    assert kf1_img in ingredients

    sheets = build_keyframe_contact_sheets(ep, state, tmp_path / "qc")
    assert len(sheets) == 1
    assert sheets[0].is_file() and sheets[0].stat().st_size > 2000

    # v3.0: Verify Prompt Poison-Word Linter & 300% Forensic Comparison generator
    poison_ep = EpisodeStoryboard(
        episode_id="ep_poison_test",
        title="毒词拦截单测",
        series_config="../series.yaml",
        target_duration_sec=5,
        shots=[
            ShotSpec(
                id="s01",
                scene="academy_classroom",
                scene_angle="master_wide",
                characters=["aemeath_school"],
                blocking_axis="Aemeath centered facing camera",
                prop_state="None",
                keyframe_prompt="Heavy-lidded smug girl with lace-like shadows, strictly no cel-shaded look",
                performance_notes="sly cat-like smirk",
                target_duration=5.0,
            )
        ],
    )
    poison_findings = [
        f for f in validate_storyboard_continuity(series, poison_ep, series_dir, tmp_path) if f.code == "PROMPT_POISON_WORD"
    ]
    flagged_text = " ".join(f.message for f in poison_findings)
    assert "heavy-lidded" in flagged_text
    assert "smug" in flagged_text
    assert "lace-like" in flagged_text
    assert "cat-like smirk" in flagged_text
    # Explicit negation ("no cel-shaded") should NOT false-positive
    assert "cel-shaded" not in flagged_text

    forensic_jpg = build_forensic_comparison(kf1_img, kf2_img, tmp_path / "qc" / "forensic.jpg")
    assert forensic_jpg.is_file() and 2000 < forensic_jpg.stat().st_size < 200_000


def test_v5_hard_gates_pose_sanitization_and_ruler_board(tmp_path: Path) -> None:
    series = SeriesConfig.from_yaml(DEMO_SERIES)
    series_dir = DEMO_SERIES.parent

    # 1. Test charadb lineart -> dark-slate non-photo-blue sketch sanitization
    raw_lineart = tmp_path / "raw_charadb" / "P002.png"
    raw_lineart.parent.mkdir(parents=True, exist_ok=True)
    im = Image.new("RGB", (320, 540), (255, 255, 255))
    for y in range(40, 480):
        im.putpixel((160, y), (10, 10, 10))
    im.save(raw_lineart)

    sanitized_pose = tmp_path / "sanitized" / "P002_blue_sketch.png"
    sanitize_charadb_pose(raw_lineart, sanitized_pose, mode="blue_sketch")
    assert sanitized_pose.is_file()
    assert not is_sanitized_pose_path(raw_lineart)
    assert is_sanitized_pose_path(sanitized_pose)

    # 2. Verify Note N-01 chained-shot continuity_ref ERROR, unsanitized pose ERROR, raw charadb ID & v4.1 poison words
    bad_ep = EpisodeStoryboard(
        episode_id="ep_v5_gate_test",
        title="v5硬门单测",
        series_config="../series.yaml",
        target_duration_sec=15,
        shots=[
            ShotSpec(
                id="s01",
                scene="academy_classroom",
                scene_angle="master_wide",
                characters=["aemeath_school"],
                blocking_axis="Left facing right",
                keyframe_prompt="Wide shot",
                target_duration=5.0,
            ),
            ShotSpec(
                id="s02",
                scene="academy_classroom",
                scene_angle="master_wide",
                characters=["aemeath_school"],
                blocking_axis="Left facing right",
                chain_from_prev_last_frame=True,
                keyframe_prompt="Chained shot",
                target_duration=5.0,
            ),
            ShotSpec(
                id="s03",
                scene="academy_classroom",
                scene_angle="master_wide",
                characters=["aemeath_school"],
                blocking_axis="Left facing right",
                continuity_refs=["s02"],  # Invalid: s02 is chained!
                pose_ref=str(raw_lineart),  # Invalid: unsanitized!
                pose_tags="standing, hands on hips",
                keyframe_prompt="Champagne-white silk-satin outfit with ZERO X-crossing (charadb P002)",
                video_prompt="She steps forward smoothly",
                target_duration=5.0,
            ),
        ],
    )
    findings = validate_storyboard_continuity(series, bad_ep, series_dir, tmp_path)
    codes = {f.code for f in findings}
    assert "CHAIN_CONT_REF_INVALID" in codes
    assert "UNSANITIZED_POSE_REF" in codes
    assert "RAW_CHARADB_ID_IN_PROMPT" in codes
    poison_msgs = " ".join(f.message for f in findings if f.code == "PROMPT_POISON_WORD")
    assert "champagne-white" in poison_msgs
    assert "silk-satin" in poison_msgs
    assert "zero x-crossing" in poison_msgs
    assert "steps forward" in poison_msgs

    # 3. Verify sanitized pose_ref pins to LAST slot and emits Explicit Image-Role Isolation
    good_shot = ShotSpec(
        id="s04",
        scene="academy_classroom",
        scene_angle="master_wide",
        characters=["aemeath_school"],
        pose_ref=str(sanitized_pose),
        pose_tags="standing, hands on hips",
        keyframe_prompt="Confident school hallway pose",
    )
    ings, _, _ = collect_shot_ingredients(series, series_dir, good_shot, tmp_path, max_ingredients=4)
    assert ings[-1] == sanitized_pose.resolve()
    prompt = compile_keyframe_prompt(
        series, good_shot, has_pose_ref=True, pose_image_index=len(ings), pose_mode="blue_sketch"
    )
    assert f"Image #{len(ings)}" in prompt
    assert "EXPLICIT IMAGE-ROLE ISOLATION" in prompt
    assert "standing, hands on hips" in prompt

    # 4. Verify Layer-1 metrics & 1:1 5-ruler canon comparison JPEG (<=180KB)
    off_img = tmp_path / "official.png"
    cand_img = tmp_path / "cand.png"
    v09_img = tmp_path / "v09.png"
    Image.new("RGBA", (540, 960), (200, 180, 170, 220)).save(off_img)
    Image.new("RGB", (768, 1376), (120, 130, 150)).save(cand_img)
    Image.new("RGB", (640, 360), (60, 65, 80)).save(v09_img)
    metrics = compute_image_metrics(cand_img)
    assert metrics["width"] == 768 and len(metrics["sha256"]) == 64
    ruler_jpg = build_canon_ruler_board(off_img, cand_img, v09_img, tmp_path / "ruler.jpg")
    assert ruler_jpg.is_file() and 2000 < ruler_jpg.stat().st_size < 180_000


def test_subtitle_generation_with_speech_windows(tmp_path: Path) -> None:
    shots = [
        (
            ShotSpec(
                id="s01",
                dialogue=[DialogueLine(speaker="aemeath", text="别生气了，说好的嘛")],
            ),
            3.0,
        ),
        (
            ShotSpec(
                id="s02",
                dialogue=[
                    DialogueLine(speaker="rover", text="我信你啊"),
                    DialogueLine(speaker="rover", text="我相信你肯定会来的"),
                ],
            ),
            4.0,
        ),
    ]
    events = build_subtitle_events(shots, speech_windows=[(0.4, 2.4), (0.3, 3.6)], dissolve_overlaps=[0.0, 0.35])
    assert len(events) == 3
    assert abs(events[0].start_sec - 0.4) < 0.01
    assert abs(events[0].end_sec - 2.4) < 0.01
    # Second shot starts at 3.0 - 0.35 = 2.65
    assert 2.9 <= events[1].start_sec < events[2].end_sec <= 6.65

    ass_file = write_ass_file(events, tmp_path / "test.ass", style=PostProductionConfig().subtitle_style)
    srt_file = write_srt_file(events, tmp_path / "test.srt")
    assert "别生气了，说好的嘛" in ass_file.read_text(encoding="utf-8-sig")
    assert "我相信你肯定会来的" in srt_file.read_text(encoding="utf-8")


@pytest.mark.skipif(not REF_VIDEO.is_file(), reason="Reference video not found")
def test_ffmpeg_probe_extract_and_full_compose_with_transitions(tmp_path: Path) -> None:
    find_binary("ffmpeg")
    info = probe_media(REF_VIDEO)
    assert info.duration > 35.0
    assert info.width > 0 and info.height > 0
    assert info.has_audio

    crop = detect_crop_box(REF_VIDEO, sample_seconds=6.0)
    assert crop is not None

    # Extract exact cut-point frame + reference frames + last frame
    refs = extract_reference_frames(REF_VIDEO, tmp_path / "refs", timestamps=[1.5, 9.5], crop_letterbox=True)
    assert len(refs) == 2 and all(p.is_file() and p.stat().st_size > 1000 for p in refs)

    shot1 = ShotSpec(
        id="t01",
        title="测试镜头1",
        trim_start=6.0,
        target_duration=2.5,
        dialogue=[DialogueLine(speaker="rover", text="别生气了，说好的嘛")],
    )
    cut_end = compute_editorial_cut_end(shot1, info.duration)
    assert abs(cut_end - 8.5) < 0.01
    cut_frame = extract_frame_at(REF_VIDEO, tmp_path / "cut.png", cut_end - 0.04)
    assert cut_frame.is_file() and cut_frame.stat().st_size > 1000

    last_f = extract_last_frame(REF_VIDEO, tmp_path / "last.png")
    assert last_f.is_file() and last_f.stat().st_size > 1000

    bgm_file = tmp_path / "bgm.wav"
    run_ffmpeg(
        [
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=330:duration=8",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(bgm_file),
        ]
    )

    shot2 = ShotSpec(
        id="t02",
        title="测试镜头2（跨幕黑场转场）",
        trim_start=9.0,
        target_duration=2.5,
        transition_in="fade_black",
        transition_duration=0.35,
        dialogue=[DialogueLine(speaker="aemeath", text="可是锁门也太过分了")],
    )
    shot3 = ShotSpec(
        id="t03",
        title="测试镜头3（叠化转场）",
        trim_start=12.0,
        target_duration=2.5,
        transition_in="dissolve",
        transition_duration=0.35,
        dialogue=[DialogueLine(speaker="aemeath", text="今晚可别想跑")],
    )
    post = PostProductionConfig(
        width=1280,
        height=720,
        fps=30,
        cinema_bars=True,
        cinema_aspect=2.35,
        bgm_ducking=True,
        burn_subtitles=True,
        auto_align_subtitles=True,
        preset="ultrafast",
        crf=23,
    )
    final_mp4 = compose_episode(
        [(shot1, REF_VIDEO), (shot2, REF_VIDEO), (shot3, REF_VIDEO)],
        work_dir=tmp_path / "post",
        output_mp4=tmp_path / "final_demo.mp4",
        post=post,
        bgm_override=bgm_file,
    )
    assert final_mp4.is_file()
    out_info = probe_media(final_mp4)
    assert out_info.width == 1280 and out_info.height == 720
    # 2.5 + 2.5 + 2.5 - 0.35 dissolve overlap ~= 7.15s
    assert 6.5 <= out_info.duration <= 7.8
    assert out_info.has_audio
