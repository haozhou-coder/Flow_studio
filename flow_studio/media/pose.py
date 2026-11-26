from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Optional

from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps


@dataclass
class PoseCatalogEntry:
    id: str
    file: str
    pose_tags: str = ""
    gender: Literal["any", "female", "male"] = "any"
    hands_free: bool = True
    mouth_clear: bool = True
    viewpoint: str = "front"
    mode: Literal["blue_sketch", "skeleton", "depth"] = "blue_sketch"


def load_pose_catalog(catalog_path: Path) -> dict[str, PoseCatalogEntry]:
    """Load optional charadb / pose metadata catalog keyed by entry id and sanitized stem."""
    if not catalog_path.is_file():
        return {}
    raw = json.loads(catalog_path.read_text(encoding="utf-8"))
    items = raw if isinstance(raw, list) else raw.get("poses", [])
    result: dict[str, PoseCatalogEntry] = {}
    for row in items:
        if not isinstance(row, dict) or not row.get("id"):
            continue
        entry = PoseCatalogEntry(
            id=str(row["id"]),
            file=str(row.get("file", "")),
            pose_tags=str(row.get("pose_tags", "")),
            gender=row.get("gender", "any"),
            hands_free=bool(row.get("hands_free", True)),
            mouth_clear=bool(row.get("mouth_clear", True)),
            viewpoint=str(row.get("viewpoint", "front")),
            mode=row.get("mode", "blue_sketch"),
        )
        result[entry.id] = entry
        if entry.file:
            result[Path(entry.file).stem] = entry
    return result


def is_sanitized_pose_path(path: Path) -> bool:
    """Return True if pose reference is properly sanitized (sanitized/ dir or 3D depth_* map)."""
    parts_lower = {p.lower() for p in path.parts}
    name_lower = path.name.lower()
    if "sanitized" in parts_lower:
        return True
    if name_lower.startswith("depth_"):
        return True
    if any(tok in name_lower for tok in ("_blue_sketch", "_skeleton", "_silhouette", "_clean_pose")):
        return True
    return False


def _detect_foreground_bbox(gray: Image.Image, threshold: int = 242) -> tuple[int, int, int, int]:
    """Find tight bounding box of non-white ink strokes on a lineart image."""
    mask = gray.point(lambda p: 255 if p < threshold else 0)
    bbox = mask.getbbox()
    if bbox is None:
        return (0, 0, gray.width, gray.height)
    return bbox


def sanitize_charadb_pose(
    input_path: Path,
    output_path: Path,
    *,
    mode: Literal["blue_sketch", "silhouette"] = "blue_sketch",
    crop_ui: bool = False,
    blank_head: bool = True,
    canvas_bg: tuple[int, int, int] = (58, 63, 74),
    line_rgb: tuple[int, int, int] = (128, 152, 178),
) -> Path:
    """Convert a charadb lineart ([線画]) pose image into a zero-identity dark-slate non-photo-blue guide.

    Eliminates 3 contamination sources before feeding Google Flow Nano Banana 2.1:
      1) Pure white paper background -> dark cool slate (#3A3F4A) aligned with v09 moody lighting.
      2) High-contrast black comic ink -> low-contrast soft blue-grey sketch lines (#8098B2).
      3) Optional head-region soft blanking so the reference girl's eyes/bangs never hijack the master card's face.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(input_path) as raw_im:
        if raw_im.mode == "RGBA":
            white_bg = Image.new("RGBA", raw_im.size, (255, 255, 255, 255))
            white_bg.alpha_composite(raw_im)
            im = white_bg.convert("RGB")
        else:
            im = raw_im.convert("RGB")

        if crop_ui:
            # Optional safe trim for raw card screenshots (removes top badge + bottom button bar)
            w, h = im.size
            im = im.crop((int(w * 0.04), int(h * 0.08), int(w * 0.96), int(h * 0.78)))

        gray = ImageOps.grayscale(im)
        # Normalize contrast so crisp line strokes map cleanly to [0..255] ink strength
        inv = ImageOps.invert(gray)
        inv = ImageEnhance.Contrast(inv).enhance(1.35)
        # Suppress faint compression noise while keeping fine finger/posture geometry
        ink_mask = inv.point(lambda p: 0 if p < 24 else min(255, int((p - 24) * 1.15)))

        bbox = _detect_foreground_bbox(gray)
        if blank_head:
            # Softly attenuate facial features inside upper ~15% of foreground height while preserving head tilt oval
            bx0, by0, bx1, by1 = bbox
            fg_h = max(1, by1 - by0)
            fg_w = max(1, bx1 - bx0)
            head_box = (
                max(0, bx0 + int(fg_w * 0.15)),
                max(0, by0 + int(fg_h * 0.02)),
                min(im.width, bx1 - int(fg_w * 0.15)),
                min(im.height, by0 + int(fg_h * 0.16)),
            )
            if head_box[2] > head_box[0] + 4 and head_box[3] > head_box[1] + 4:
                head_crop = ink_mask.crop(head_box)
                # Blur interior face strokes and reduce opacity so only overall head tilt/scale remains
                softened = head_crop.filter(ImageFilter.GaussianBlur(radius=3.0)).point(lambda p: int(p * 0.42))
                ink_mask.paste(softened, head_box)

        if mode == "silhouette":
            # Broaden lines slightly into a clean low-detail posture silhouette (minimizes T-shirt/shorts wrinkle bleed)
            sil = ink_mask.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(radius=1.8))
            sil = sil.point(lambda p: min(175, int(p * 0.72)))
            base = Image.new("RGB", im.size, canvas_bg)
            tint = Image.new("RGB", im.size, (108, 118, 134))
            out = Image.composite(tint, base, sil)
        else:
            # Default: Non-photo-blue soft posture sketch on dark cool slate canvas
            soft_ink = ink_mask.filter(ImageFilter.GaussianBlur(radius=0.45)).point(lambda p: int(p * 0.82))
            base = Image.new("RGB", im.size, canvas_bg)
            blue_layer = Image.new("RGB", im.size, line_rgb)
            out = Image.composite(blue_layer, base, soft_ink)

        # Ensure output stays crisp yet clean PNG
        out.save(output_path, format="PNG", optimize=True)
    return output_path
