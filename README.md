# 💡 Man Lamp

**A printable kneeling-statue desk lamp engineered for real lamp hardware — E27, E14, G9, and G4 — sized and split for a Bambu Lab A1 mini.**

[![Bambu Lab A1 mini](https://img.shields.io/badge/printer-Bambu%20Lab%20A1%20mini%20(180%C2%B3)-00AE42?style=flat-square)](https://github.com/worxbend/man-lamp/releases/tag/v1.0.0)
[![Built with manifold3d](https://img.shields.io/badge/CAD-Python%20%2B%20manifold3d-3776AB?style=flat-square)](https://github.com/elalish/manifold)
[![Sockets](https://img.shields.io/badge/sockets-E27%20%7C%20E14%20%7C%20G9%20%7C%20G4-F5A623?style=flat-square)](#-choose-your-socket)
[![Release v1.0.0](https://img.shields.io/badge/release-v1.0.0%20(STLs%20%2B%20ZIPs)-blueviolet?style=flat-square)](https://github.com/worxbend/man-lamp/releases/tag/v1.0.0)

![Man Lamp lineup: E27, E14, G9, and G4](docs/hero.png)

The raw AI-generated sculpture came as a 245 MB solid mesh with a fake bulb fused between the knees and feet hovering 3.5 mm above the build plate. This repo turns it into a **clean, parametric, watertight lamp family** in four scales matched 1:1 to standard sockets:

- 🔌 **Four real socket standards**: **E27** (Ø37 mm), **E14** (Ø28 mm), **G9** (Ø18 mm), and **G4** (Ø10 mm)
- 📐 **Verified for 180 × 180 × 180 mm beds**: every build script fails loudly if any part isn't a valid manifold or exceeds the A1 mini build volume
- 🎯 **Tilted `fit_test.stl` for every socket**: test 3–4 bore diameters printed at the exact **27.7°** sleeve angle in ~15 minutes before committing to a full print
- ⚖️ **Leveled, flat base**: pitched `-2.65°` and trimmed flat so both knees *and* feet sit flush on `Z = 0`
- 🧩 **Flat-bed split joints**: multi-part builds (**E27** / **E14**) use separate chamfered dowel pins so every mating face prints 100% flat on the plate
- 🐍 **100% parametric Python**: tweak `SOCKET_D`, `HOLE_CLEAR`, or `SCALE` and regenerate fresh STLs in one command

---

## How it goes together

```
                    ┌──────────────────────────────────────────┐
                    │   upper torso (E27 / E14 split at waist) │
                    └──────────────────┬───────────────────────┘
                                  2× Ø8 dowel pins
                    ┌──────────────────┴───────────────────────┐
  cord + switch ────┼───► rear exit (between feet)             │
                    │         └─ cylindrical sleeve (27.7° up) │
                    │              └─ real lamp socket         │
                    │                   └─ LED bulb (front)    │
                    └──────────────────────────────────────────┘
                        flat leveled knees + feet on Z = 0
```

![Exploded assembly for Bambu Lab A1 mini: E27 vs E14](docs/exploded.png)

---

## Choose Your Socket

> **Download ready-to-print ZIPs, individual STLs, and source models from [GitHub Release `v1.0.0`](https://github.com/worxbend/man-lamp/releases/tag/v1.0.0).**

| Variant | Socket Body Ø (CAD Bore) | Scale | Assembled Size (mm) | Volume | A1 mini Parts | Filament | Release Bundle |
|---|---:|---:|---:|---:|---|---|---|
| **E27** | `37.0 mm` (`Ø37.2`) | `2.28×` | `177 × 197 × 337` | `2,709 cm³` | 4 body parts + 4 pins | **PETG** (lower) | [`man-lamp-e27-a1mini.zip`](https://github.com/worxbend/man-lamp/releases/download/v1.0.0/man-lamp-e27-a1mini.zip) |
| **E14** | `28.0 mm` (`Ø28.2`) | `1.78×` | `138 × 154 × 263` | `1,290 cm³` | **2 body parts** + 2 pins | **PETG** (lower) | [`man-lamp-e14-a1mini.zip`](https://github.com/worxbend/man-lamp/releases/download/v1.0.0/man-lamp-e14-a1mini.zip) |
| **G9** | `18.0 mm` (`Ø18.2`) | `1.20×` | `93 × 104 × 177` | `396 cm³` | **1 single piece** | **PETG** (220V LED) | [`man-lamp-g9-a1mini.zip`](https://github.com/worxbend/man-lamp/releases/download/v1.0.0/man-lamp-g9-a1mini.zip) |
| **G4** | `10.0 mm` (`Ø10.2`) | `1.00×` | `78 × 86 × 148` | `230 cm³` | **1 single piece** | **PLA or PETG** (12V LED) | [`man-lamp-g4-a1mini.zip`](https://github.com/worxbend/man-lamp/releases/download/v1.0.0/man-lamp-g4-a1mini.zip) |

### Hardware / Cord-with-Switch Guide

| Variant | Recommended Socket & Cord | Bulb Fit | Notes |
|---|---|---|---|
| **E27** | Standard smooth/threaded E27 Ø37 mm socket (same spec as [`worxbend/plastic-lighthouse`](https://github.com/worxbend/plastic-lighthouse)) | A60 (`Ø60 mm`), G45, ST64 LED | Use cool LED bulbs only; PETG required near socket (~60 °C base). |
| **E14** | **IKEA STRÅLA** cord set (`Ø28 mm`, 4 m cord + switch) or salt-lamp E14 cord with switch/dimmer | G45 / P45 (`Ø45 mm`), C35 candle | Best plug-and-play mains option; only 2 halves, no ankle cuts. |
| **G9** | Ceramic G9 socket (`Ø18 mm`) with leads + inline-switch 220V EU cord (joined with WAGO 221 / heatshrink) | G9 LED capsule (`Ø15–18 mm`, 3–5 W) | Sweet spot for a **single-piece** 220V print on A1 mini (177 mm). |
| **G4** | Ceramic G4 socket (`Ø9–10 mm`) + 12V DC power adapter with inline switch (or 5V USB equivalent) | G4 12V LED capsule (`Ø10–12 mm`) | Touch-safe low voltage, virtually zero heat — safe to print in **PLA**. |

---

## Print Settings (Bambu Lab A1 mini)

| Setting | Lower Body / Single-Piece | Upper Torso (E27 / E14) | Fit Test & Pins |
|---|---|---|---|
| Material | **PETG** (PLA ok for 12V **G4**) | PETG or PLA | Match lower body material |
| Layer height | `0.20 mm` (`0.16 mm` for finer detail) | `0.16–0.20 mm` | `0.20 mm` |
| Walls | 3–4 (`1.2–1.6 mm`) | 3 | 3–4 |
| Infill | 10–15% Gyroid | 10–15% Gyroid | 20% |
| Supports | **Tree (organic)**, build plate + bore | Tree under elbows & chin | Minimal / none |

### Assembly Steps

1. **Print `fit_test.stl` first** for your chosen socket. Each bore is printed at the exact **27.7°** angle and marked with front notches (`1` = tightest → `3`/`4` = loosest).
   - **E27:** `Ø36.9 / Ø37.2 / Ø37.5 mm` (1 / 2 / 3 notches)
   - **E14:** `Ø26.2 / Ø27.2 / Ø28.2 / Ø28.6 mm` (1 / 2 / 3 / 4 notches)
   - **G9:** `Ø17.2 / Ø18.2 / Ø18.8 / Ø19.5 mm` (1 / 2 / 3 / 4 notches)
   - **G4:** `Ø9.2 / Ø9.7 / Ø10.2 / Ø10.8 mm` (1 / 2 / 3 / 4 notches)
2. If your socket prefers a different bore, update `SOCKET_D` / `HOLE_CLEAR` in the matching `build_lamp*.py` script and regenerate.
3. Print the body part(s) and pins (every split piece is pre-oriented flat on its cut face).
4. Glue the dowel pins (`part*_pins.stl`) with CA / epoxy if using **E27** or **E14**.
5. Feed the cord out the rear exit between the feet, seat the socket snugly into the sleeve, and install your LED bulb.

---

## Renders & Technical Cutaways

### Scale Lineup (Light Background Reference)
![True-to-scale light lineup](preview_lineup.png)

### E27 — `2.28×` · `177 × 197 × 337 mm` · 4 parts + pins
[`build_lamp.py`](build_lamp.py) · [`stl/`](stl) · Sleeve: `Ø37.2 mm` ID × `Ø42.0 mm` OD × `52.4 mm` long.

![E27 technical sheet](preview.png)

### E14 — `1.78×` · `138 × 154 × 263 mm` · 2 parts + pins
[`build_lamp_e14.py`](build_lamp_e14.py) · [`stl_e14/`](stl_e14) · Sleeve: `Ø28.2 mm` ID × `Ø33.0 mm` OD × `40.9 mm` long.

![E14 technical sheet](preview_e14.png)

### G9 — `1.20×` · `93 × 104 × 177 mm` · Single-Piece A1 mini
[`build_lamp_g9.py`](build_lamp_g9.py) · [`stl_g9/`](stl_g9) · Sleeve: `Ø18.2 mm` ID × `Ø23.0 mm` OD × `27.6 mm` long.

![G9 technical sheet](preview_g9.png)

### G4 — `1.00×` · `78 × 86 × 148 mm` · Single-Piece Compact 12V
[`build_lamp_g4.py`](build_lamp_g4.py) · [`stl_g4/`](stl_g4) · Sleeve: `Ø10.2 mm` ID × `Ø15.0 mm` OD × `23.0 mm` long.

![G4 technical sheet](preview_g4.png)

<details>
<summary>Original unmodified source sculpture (150 mm, solid mesh before modification)</summary>

![Original source sculpture views](docs/original_views.png)

</details>

---

## Customize & Regenerate

All geometry parameters live at the top of each script (`SCALE`, `SOCKET_D`, `HOLE_CLEAR`, `SLEEVE_WALL`, `PITCH_DEG`, `BOTTOM_TRIM`, `Z_SPLIT`, `Y_SPLIT`):

```bash
uv run --with manifold3d --with numpy python3 build_lamp.py       # E27 -> stl/
uv run --with manifold3d --with numpy python3 build_lamp_e14.py   # E14 -> stl_e14/
uv run --with manifold3d --with numpy python3 build_lamp_g9.py    # G9  -> stl_g9/
uv run --with manifold3d --with numpy python3 build_lamp_g4.py    # G4  -> stl_g4/
```

> Note: the 234 MB raw source binary STL (`man statue 3d model.stl`) is git-ignored locally to stay under GitHub's 100 MB git limit and is archived directly in [GitHub Release `v1.0.0`](https://github.com/worxbend/man-lamp/releases/tag/v1.0.0) alongside the 59 MB `.3mf` source mesh.

---

<sub>Built with Python + <a href="https://github.com/elalish/manifold">manifold3d</a> · Sized for Bambu Lab A1 mini · E27 socket spec shared with <a href="https://github.com/worxbend/plastic-lighthouse">plastic-lighthouse</a></sub>
