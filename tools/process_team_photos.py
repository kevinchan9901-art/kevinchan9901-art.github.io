#!/usr/bin/env python3
"""Crop and lightly grade the About-section team photos, then write
JPEG + WebP (no EXIF) plus base64 copies for the materialize workflow."""
from __future__ import annotations

import base64
import io
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SRC = Path("/workspace/team-photos")
OUT = ROOT / "assets"
B64 = ROOT / "_b64" / "assets"
PREVIEW = Path("/workspace/hipi-gomall-after-shots")

# Stylistic crops on the originals (team1 1280x720, team2 1280x960).
# team2 follows the intended tight frame on the four people and green wall,
# with the bottom raised enough to drop most of the table clutter.
DINNER_BOX = (16, 24, 1264, 672)
OFFICE_BOX = (445, 95, 1070, 688)

# Shared mild contrast / gamma, photo-specific white balance so the pair
# feels consistent without looking retouched.
DINNER_GRADE = dict(wb=(0.99, 1.00, 1.03), contrast=1.06, sat=0.95, gamma=0.98, lift=0.012)
OFFICE_GRADE = dict(wb=(1.03, 0.99, 1.00), contrast=1.06, sat=0.94, gamma=0.98, lift=0.016)


def grade(im: Image.Image, *, wb, contrast, sat, gamma, lift) -> Image.Image:
    arr = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0
    arr = arr * np.array(wb, dtype=np.float32)
    arr = np.clip(arr, 0, 1) ** gamma
    arr = (arr - 0.5) * contrast + 0.5 + lift
    luma = arr[..., 0] * 0.2126 + arr[..., 1] * 0.7152 + arr[..., 2] * 0.0722
    arr = luma[..., None] + (arr - luma[..., None]) * sat
    arr = np.clip(arr, 0, 1)
    return Image.fromarray((arr * 255 + 0.5).astype(np.uint8))


def load_crop(path: Path, box) -> Image.Image:
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    return im.crop(box)


def save_pair(im: Image.Image, stem: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    B64.mkdir(parents=True, exist_ok=True)
    for fmt, name, kw in (
        ("JPEG", f"{stem}.jpg", dict(quality=85, optimize=True, progressive=True, subsampling=1)),
        ("WEBP", f"{stem}.webp", dict(quality=82, method=6)),
    ):
        buf = io.BytesIO()
        im.save(buf, fmt, **kw)
        data = buf.getvalue()
        (OUT / name).write_bytes(data)
        (B64 / f"{name}.b64").write_text(base64.b64encode(data).decode(), encoding="ascii")
        print(f"{name} {im.size[0]}x{im.size[1]} {len(data)} bytes")


def main() -> None:
    dinner = grade(load_crop(SRC / "team1-dinner.jpg", DINNER_BOX), **DINNER_GRADE)
    office = grade(load_crop(SRC / "team2-original.jpg", OFFICE_BOX), **OFFICE_GRADE)
    save_pair(dinner, "team")
    save_pair(office, "team2")
    PREVIEW.mkdir(parents=True, exist_ok=True)
    # Standalone preview of the cleaned office photo (not for the repo).
    office.save(PREVIEW / "team2-cleaned.jpg", "JPEG", quality=90, optimize=True, progressive=True)
    office.save(PREVIEW / "team2-cleaned.webp", "WEBP", quality=88, method=6)
    print("preview", PREVIEW / "team2-cleaned.jpg")


if __name__ == "__main__":
    main()
