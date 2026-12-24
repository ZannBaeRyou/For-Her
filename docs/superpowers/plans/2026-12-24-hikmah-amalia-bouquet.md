# HIKMAH AMALIA Bouquet Web App — Implementation Plan

> **For agentic workers:** Executing inline via `superpowers:executing-plans`. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the clean, responsive static web app in `d:\Project\HER` displaying the *thumbelina* flower bouquet crafted from ~14,000 random uppercase `HIKMAHAMALIA` letters with the user's MP3 instrumental and all approved interactive/atmospheric features.

**Architecture:** A reproducible Python preprocessing script (`scripts/prepare_bouquet.py`) strips the wooden chair and floor corner from the source photo, sharpens petal edges (`unsharp` + CLAHE), outputs a tight transparent `assets/bouquet_cutout.webp`, and embeds it into `index.html`. The production `index.html` is pure HTML/CSS/Vanilla JS (zero external CDN or build dependencies) using Canvas 2D with an offscreen high-resolution baked mosaic cache for 60 FPS performance, plus `<audio src="./assets/music.mp3">` connected through a graceful Web Audio `AnalyserNode`.

**Tech Stack:** Python 3.14 (`opencv-python`, `pillow`, `numpy`), HTML5 Canvas 2D, Vanilla JS, Web Audio API, CSS3.

**Spec:** `docs/superpowers/specs/2026-12-24-hikmah-amalia-bouquet-design.md`

## Global Constraints
- Pure black canvas stage, zero external CDN dependencies (must work offline and on mobile).
- Bouquet letters strictly uppercase and randomly picked from `HIKMAHAMALIA` (`"HIKMAHAMALIA"`), density `Ultra` (`STEP_X = 2.85`, `STEP_Y = 3.05`), photo depth `32%` (`0.32`).
- Audio asset copied verbatim to `assets/music.mp3` (MP3 ID3, 954,244 bytes), smooth fade-in on `"ketuk untuk membuka"`, `loop`, mute toggle.
- Included features: Tap-to-Bloom intro, Pinch/wheel/double-click zoom & pan (`1×–4.2×`), sparkle letter trail on swipe/tap, Audio-Reactive Glow (graceful fallback on restricted origins), Auto-Hide HUD (`3.2s` idle), Gyroscope Parallax (safe iOS permission inside intro gesture), occasional falling petal letters (`~3.2–5.0s`), Time-of-Day Aura (`05–15` Champagne Gold / `15–18` Sunset Peach / `18–05` Midnight Lavender), clean `1080×1920` PNG wallpaper export.
- Excluded (must NOT be present): long-press firefly gather, WhatsApp/OG preview meta tags, text messages/watermarks, TikTok HUD/sliders.

## Review Focus
- `file://` audio playback + `createMediaElementSource` CORS restriction: must never break playback or crash rendering if `AnalyserNode` fails or outputs zeros.
- High-DPI (`devicePixelRatio` 2–3) mobile resize and portrait (~360px) layout: bouquet must stay centered without clipping or tiny HUD overflow.
- Wallpaper export (`1080×1920` PNG): must remain spotless black background + aura + bouquet + soft specks with zero UI icons or watermark text.
- Gyroscope `DeviceOrientationEvent.requestPermission()` on iOS Safari: must execute inside the user click gesture and fail silently if denied/unsupported.
- Double-tap/pinch/drag conflict: dragging while zoomed or pinching with 2 fingers must not accidentally trigger a single-tap burst.

---

### Task 1: Assets & Reproducible Bouquet Extraction Script
**Files:**
- Create: `assets/source_bouquet.jpg`
- Create: `assets/music.mp3`
- Create: `scripts/prepare_bouquet.py`
- Output: `assets/bouquet_cutout.webp`

- [ ] Copy source photo to `assets/source_bouquet.jpg` and uploaded MP3 to `assets/music.mp3`.
- [ ] Write `scripts/prepare_bouquet.py` with GrabCut chair/floor masking, airy sprig recovery, gentle unsharp + CLAHE sharpening, tight bounding-box crop, and WebP save (`quality=92`). Add `--embed` flag that safely replaces the `data:image/webp;base64,...` placeholder/constant in `index.html`.
- [ ] Run `py scripts/prepare_bouquet.py` and verify `assets/bouquet_cutout.webp` exists, has valid RGBA transparency, and removes chair/floor cleanly.

### Task 2: Production `index.html` Web App
**Files:**
- Create: `index.html`

- [ ] Author pure standalone HTML/CSS/Vanilla JS `index.html` (zero external CDNs, `<title>For You</title>`, inline CSS) implementing all locked-in features and graceful fallbacks.
- [ ] Run `py scripts/prepare_bouquet.py --embed` to bake `assets/bouquet_cutout.webp` into `index.html`.
- [ ] Verify zero unresolved placeholders, zero external CDN links, and clean JS syntax via `node --check`.

### Task 3: End-to-End Verification & Visual Check
- [ ] Serve `d:\Project\HER` temporarily over localhost HTTP (`py -m http.server`) and open in the `browser` subagent to verify: intro overlay renders cleanly, clicking `"ketuk untuk membuka"` transitions smoothly, bouquet blooms into sharp `HIKMAHAMALIA` letters on pure black with zero chair residue, `assets/music.mp3` loads with HTTP 200, utility icons appear & work, zero console errors.
- [ ] Visually inspect the browser screenshot and stop the temporary server cleanly.

### Task 4: Concise Project Documentation
**Files:**
- Create: `README.md`

- [ ] Write a short, clear Indonesian `README.md` explaining structure, how to open/preview, private hosting note, and how to swap photo/music cleanly.
