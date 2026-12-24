"""Cleanly isolate and sharpen the thumbelina bouquet photo into assets/bouquet_cutout.webp.

Usage:
    py scripts/prepare_bouquet.py           # regenerate assets/bouquet_cutout.webp
    py scripts/prepare_bouquet.py --embed   # regenerate WebP and embed base64 into index.html
"""
from __future__ import annotations

import argparse
import base64
import io
import re
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC_IMG = ROOT / "assets" / "source_bouquet.jpg"
OUT_WEBP = ROOT / "assets" / "bouquet_cutout.webp"
INDEX_HTML = ROOT / "index.html"


def extract_and_sharpen(src_path: Path) -> Image.Image:
    img = cv2.imread(str(src_path))
    if img is None:
        raise FileNotFoundError(f"Could not read source image: {src_path}")
    h, w = img.shape[:2]

    # Polygon loosely enclosing the bouquet blooms, airy sprigs, and pleated white paper wrap.
    bouquet_poly = np.array(
        [
            [13, 255], [40, 232], [85, 250], [118, 228], [160, 200],
            [220, 175], [285, 170], [340, 195], [398, 210], [435, 255],
            [478, 268], [478, 290], [432, 315], [440, 355], [420, 385],
            [445, 435], [415, 470], [358, 468], [326, 472], [295, 502],
            [309, 535], [312, 578], [306, 603], [280, 610], [228, 606],
            [195, 590], [178, 560], [181, 526], [198, 502], [175, 488],
            [144, 444], [115, 438], [80, 412], [68, 378], [52, 352],
            [44, 310], [34, 286],
        ],
        np.int32,
    )

    mask = np.zeros((h, w), np.uint8)
    mask[:] = cv2.GC_BGD

    poly_mask = np.zeros((h, w), np.uint8)
    cv2.fillPoly(poly_mask, [bouquet_poly], 1)
    mask[poly_mask == 1] = cv2.GC_PR_FGD

    # Sure foreground: pleated white wrap skirt & dense central floral dome.
    wrap_sure = np.array(
        [
            [196, 514], [288, 514], [304, 548], [306, 584], [296, 601],
            [265, 605], [225, 600], [196, 584], [185, 558], [189, 530],
        ],
        np.int32,
    )
    cv2.fillPoly(mask, [wrap_sure], cv2.GC_FGD)

    center_sure = np.array(
        [
            [110, 290], [240, 250], [370, 270], [390, 360],
            [335, 430], [240, 465], [140, 425], [85, 360],
        ],
        np.int32,
    )
    cv2.fillPoly(mask, [center_sure], cv2.GC_FGD)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Pure black background & wooden chair regions.
    mask[(gray < 14) & (mask != cv2.GC_FGD)] = cv2.GC_BGD

    chair_back = np.array(
        [[0, 120], [140, 120], [162, 218], [125, 248], [60, 260], [0, 305]],
        np.int32,
    )
    cb_mask = np.zeros((h, w), np.uint8)
    cv2.fillPoly(cb_mask, [chair_back], 1)
    mask[(cb_mask == 1) & (~((hsv[:, :, 1] > 110) | (hsv[:, :, 2] > 175)))] = cv2.GC_BGD

    mask[612:, :] = cv2.GC_BGD
    mask[455:, :140] = cv2.GC_BGD
    mask[495:, 315:] = cv2.GC_BGD

    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    cv2.grabCut(img, mask, None, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_MASK)

    fg = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype("uint8")

    # Recover delicate bright sprigs radiating into pure black sky.
    sky_zone = np.zeros((h, w), np.uint8)
    sky_zone[:245, 160:] = 1
    sky_zone[210:485, 360:] = 1
    sky_zone[200:260, 12:120] = 1
    wood_excl = np.zeros((h, w), np.uint8)
    cv2.fillPoly(
        wood_excl,
        [np.array([[0, 120], [140, 120], [162, 218], [125, 248], [0, 300]], np.int32)],
        1,
    )
    sky_zone[wood_excl == 1] = 0

    sprigs = ((sky_zone == 1) & (gray > 48)).astype(np.uint8) * 255
    combined = cv2.bitwise_or(fg, sprigs)

    # Tight wrap silhouette clipping below y=495.
    wrap_clip = np.zeros((h, w), np.uint8)
    wrap_clip[:502, :] = 255
    exact_wrap = np.array(
        [
            [194, 495], [296, 495], [312, 535], [313, 580], [304, 606],
            [275, 611], [222, 605], [190, 588], [176, 560], [180, 526],
        ],
        np.int32,
    )
    cv2.fillPoly(wrap_clip, [exact_wrap], 255)
    combined = cv2.bitwise_and(combined, wrap_clip)
    combined[442:505, :138] = 0

    # Filter out tiny isolated noise specks while preserving fine top sprigs.
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(combined)
    clean = np.zeros_like(combined)
    for i in range(1, num_labels):
        if stats[i, cv2.CC_STAT_AREA] >= 6 or (
            stats[i, cv2.CC_STAT_TOP] < 260 and stats[i, cv2.CC_STAT_AREA] >= 2
        ):
            clean[labels == i] = 255

    alpha = cv2.GaussianBlur(clean, (3, 3), 0.7)

    # Tight bounding-box crop around the isolated bouquet.
    ys, xs = np.where(alpha > 24)
    x0, x1 = max(0, int(xs.min()) - 6), min(w, int(xs.max()) + 6)
    y0, y1 = max(0, int(ys.min()) - 6), min(h, int(ys.max()) + 6)
    crop_bgr = img[y0:y1, x0:x1].astype(np.float32)
    crop_a = alpha[y0:y1, x0:x1]

    # Gentle unsharp mask + local CLAHE contrast boost so individual petals pop crisply.
    blur = cv2.GaussianBlur(crop_bgr, (0, 0), 1.15)
    sharp = np.clip(crop_bgr * 1.48 - blur * 0.48, 0, 255).astype(np.uint8)
    lab = cv2.cvtColor(sharp, cv2.COLOR_BGR2LAB)
    clahe = cv2.createCLAHE(clipLimit=1.8, tileGridSize=(8, 8))
    lab[:, :, 0] = clahe.apply(lab[:, :, 0])
    sharp_bgr = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

    rgba = np.dstack([cv2.cvtColor(sharp_bgr, cv2.COLOR_BGR2RGB), crop_a])
    return Image.fromarray(rgba, mode="RGBA")


def embed_into_html(webp_bytes: bytes, html_path: Path) -> None:
    if not html_path.exists():
        raise FileNotFoundError(f"index.html not found: {html_path}")
    b64 = base64.b64encode(webp_bytes).decode("ascii")
    html = html_path.read_text(encoding="utf-8")

    if "__BOUQUET_SHARP_WEBP_B64__" in html:
        updated = html.replace("__BOUQUET_SHARP_WEBP_B64__", b64, 1)
    else:
        pattern = r'(const WEBP_B64 = ")[A-Za-z0-9+/=]+(")'
        updated, count = re.subn(pattern, rf"\g<1>{b64}\g<2>", html, count=1)
        if count != 1:
            raise ValueError("Could not find WEBP_B64 constant in index.html")

    html_path.write_text(updated, encoding="utf-8")
    print(f"Embedded WebP ({len(b64)} base64 chars) into {html_path.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--embed", action="store_true", help="Embed WebP base64 into index.html")
    args = parser.parse_args()

    OUT_WEBP.parent.mkdir(parents=True, exist_ok=True)
    pil_img = extract_and_sharpen(SRC_IMG)
    buf = io.BytesIO()
    pil_img.save(buf, format="WEBP", quality=92)
    webp_bytes = buf.getvalue()
    OUT_WEBP.write_bytes(webp_bytes)
    print(f"Saved {OUT_WEBP} ({pil_img.size[0]}x{pil_img.size[1]}, {len(webp_bytes)} bytes)")

    if args.embed:
        embed_into_html(webp_bytes, INDEX_HTML)


if __name__ == "__main__":
    main()
