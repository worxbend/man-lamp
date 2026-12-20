# 💡 Man Lamp

> *"What if Michelangelo sculpted David, gave him a beard, made him kneel, and then someone said: **'Cool, now wire him to 220 volts'**?"*

**A gloriously absurd, surprisingly over-engineered, 3D-printable kneeling-statue desk lamp — built for real E27, E14, G9, and G4 lamp hardware and verified to fit a Bambu Lab A1 mini.**

[![Bambu Lab A1 mini](https://img.shields.io/badge/printer-Bambu%20Lab%20A1%20mini%20(180%C2%B3)-00AE42?style=flat-square)](https://github.com/worxbend/man-lamp/releases/tag/v1.0.0)
[![Built with manifold3d](https://img.shields.io/badge/CAD-Python%20%2B%20manifold3d-3776AB?style=flat-square)](https://github.com/elalish/manifold)
[![Size Matters](https://img.shields.io/badge/sockets-E27%20%7C%20E14%20%7C%20G9%20%7C%20G4-F5A623?style=flat-square)](#-choose-your-size-no-judgment)
[![Release v1.0.0](https://img.shields.io/badge/release-v1.0.0%20(30%20files)-blueviolet?style=flat-square)](https://github.com/worxbend/man-lamp/releases/tag/v1.0.0)
[![Vibe](https://img.shields.io/badge/vibe-100%25%20turned%20on-ff69b4?style=flat-square)](#-renders--technical-cutaways)

![Man Lamp lineup: E27, E14, G9, and G4](docs/hero.png)

He's holding his head in his hands because he just saw how many hours the E27 version takes to print.

---

## Wait… why does this exist?

The original AI-generated sculpture arrived as a **245 MB solid chunk of 4.9 million triangles** with:
1. A fake, non-functional plastic bulb fused straight into his lap,
2. His feet mysteriously levitating **3.5 mm** off the build plate like he's doing core Pilates, and
3. Zero holes for an actual socket or wire.

Clearly, the only reasonable engineering response was to write **four parametric Python CAD scripts** with [`manifold3d`](https://github.com/elalish/manifold), give him proper posture, carve a precision-machined **27.7° angled socket tunnel** straight through his pelvis, and offer **four different sizes** so everyone can find their comfort zone:

- 🔌 **Four real socket standards**: from *"compensating for something"* (**E27**, 337 mm tall) down to *"it's cold in here"* (**G4**, 148 mm tall)
- 📐 **Bambu Lab A1 mini certified (`180 × 180 × 180 mm`)**: every script throws an assertion error if any part dares exceed the bed
- 🎯 **Tilted `fit_test.stl` included for every size**: test 3–4 bore tolerances at the exact **27.7°** print angle in 15 minutes before spending 400 g of PETG discovering your socket is 0.4 mm too girthy
- ⚖️ **Flat, grounded posture**: pitched `-2.65°` and trimmed flat so both knees *and* feet sit flush on `Z = 0` — no more awkward rocking
- 🧩 **Flat-bed split joints**: multi-part builds (**E27** / **E14**) use separate chamfered dowel pins so every cut face lies 100% flat on the PEI sheet
- 🐍 **100% parametric Python**: tweak `SOCKET_D`, `HOLE_CLEAR`, or `SCALE` and generate fresh watertight STLs in seconds

---

## Anatomy of a Bright Idea

```
                    ┌──────────────────────────────────────────┐
                    │   upper torso (hands on head in regret)  │
                    └──────────────────┬───────────────────────┘
                                  2× Ø8 dowel pins
                    ┌──────────────────┴───────────────────────┐
  cord + switch ────┼───► discreet rear exit (between feet)    │
                    │         └─ cylindrical sleeve (27.7° up) │
                    │              └─ real lamp socket         │
                    │                   └─ glowing LED bulb    │
                    └──────────────────────────────────────────┘
                        flat leveled knees + feet on Z = 0
```

![Exploded assembly for Bambu Lab A1 mini: E27 vs E14](docs/exploded.png)

---

## Choose Your Size (No Judgment)

> **Grab ready-to-print ZIP packs, individual STLs, and raw source files from [GitHub Release `v1.0.0`](https://github.com/worxbend/man-lamp/releases/tag/v1.0.0).**

| Edition | Personality | Socket Ø (Bore) | Scale | Size (mm) | Volume | A1 mini Parts | Filament | Download |
|---|---|---:|---:|---:|---:|---|---|---|
| **E27** | *"Big Bulb Energy"* | `37.0 mm` (`Ø37.2`) | `2.28×` | `177 × 197 × 337` | `2,709 cm³` | 4 parts + 4 pins | **PETG** (lower) | [`man-lamp-e27-a1mini.zip`](https://github.com/worxbend/man-lamp/releases/download/v1.0.0/man-lamp-e27-a1mini.zip) |
| **E14** | *"Sweet Spot / IKEA Ready"* | `28.0 mm` (`Ø28.2`) | `1.78×` | `138 × 154 × 263` | `1,290 cm³` | **2 parts** + 2 pins | **PETG** (lower) | [`man-lamp-e14-a1mini.zip`](https://github.com/worxbend/man-lamp/releases/download/v1.0.0/man-lamp-e14-a1mini.zip) |
| **G9** | *"One-Plate Wonder"* | `18.0 mm` (`Ø18.2`) | `1.20×` | `93 × 104 × 177` | `396 cm³` | **1 single piece!** | **PETG** (220V LED) | [`man-lamp-g9-a1mini.zip`](https://github.com/worxbend/man-lamp/releases/download/v1.0.0/man-lamp-g9-a1mini.zip) |
| **G4** | *"Pocket Rocket (12V)"* | `10.0 mm` (`Ø10.2`) | `1.00×` | `78 × 86 × 148` | `230 cm³` | **1 single piece!** | **PLA or PETG** | [`man-lamp-g4-a1mini.zip`](https://github.com/worxbend/man-lamp/releases/download/v1.0.0/man-lamp-g4-a1mini.zip) |

### Hardware, Cords & Bulbs — Where to Buy (Ukraine / EU Guide)

Every variant below can be assembled **without soldering** using parts stocked across **Епіцентр (`epicentrk.ua`)**, **Rozetka (`rozetka.com.ua`)**, **Prom.ua (`prom.ua`)**, and **IKEA**.

| Edition | Socket + Cord with Switch | Recommended LED Bulb (Warm 2700–3000K) | Approx. Budget (UA) |
|---|---|---|---:|
| **G4 (12V)** *(PLA-safe, works from Power Bank!)* | • Ceramic mini G4 holder `Ø8–10 mm` (`ElectroHouse EH-LMP-1298`, `Horoz`, `Lemanso`) — **not** the `Ø17 mm` combo `G4/G5.3/G6.35`!<br>• DC `5.5×2.1` female screw-terminal adapter (*«гніздо DC 5.5x2.1 мама клемник під гвинт»*)<br>• DC `5.5×2.1` inline-switch cable (*«кабель DC 5.5x2.1 з вимикачем»*)<br>• Any `12V 1A` router PSU or `USB → 12V` power-bank cable | **Silicone LED G4 12V capsule** `2W–3W`, `2700–3000K`, `Ø10–13 × 35–38 mm` (*Feron LB-420 / LB-422*, *Videx G4e*, *Eurolamp*, *Biom*, *Sivio*) | `~150–300 ₴` |
| **G4 (220V)** *(minimal parts, use PETG)* | • Ceramic mini G4 holder `Ø8–10 mm` rated `250V`<br>• `220V` cord with EU plug & inline switch (`2×0.5`, 1.5 m: *E.NEXT*, *EMT*, *Profix*, *Євросвітло*)<br>• `2× WAGO 221-2411` inline lever connectors | **LED G4 220V capsule** `2W–3W`, `3000K`, `Ø10–13 × 35–38 mm` (*Feron LB-423*, *Videx*, *Horoz*, *Biom* — **check 220V label, never plug a 12V bulb into 220V!**) | `~160–290 ₴` |
| **G9 (220V)** *(single-piece 177 mm A1 mini)* | • Ceramic G9 holder `Ø18 mm` with leads (*Lemanso*, *Horoz*, *ElectroHouse*, *Brille*)<br>• `220V` cord with EU plug & inline switch + `2× WAGO 221-2411` | **LED G9 capsule** `3W–5W`, `3000K`, `Ø14–16 × 49–55 mm` (*Eurolamp*, *Electrum*, *Osram*, *Brille*, *Bellight*) | `~170–320 ₴` |
| **E14 (220V)** *(plug-and-play, 2 parts)* | • **IKEA STRÅLA** cord set (`Ø28 mm`, 4 m + switch), **or**<br>• Ready-made *«патрон E14 зі шнуром і вимикачем»* / *«шнур для соляної лампи E14»* (*Lemanso*, *Фабрика Едисона*) | **LED E14 globe G45 / P45** `4W–6W`, `2700–3000K` (filament or frosted: *IKEA SOLHETTA*, *ETRON*, *Brille*, *Eurolamp*, *Luxel*) or **C35** candle | `~180–380 ₴` |
| **E27 (220V)** *(full-size 337 mm showcase)* | • Smooth/threaded E27 `Ø37 mm` socket + inline-switch cord (same spec as [`worxbend/plastic-lighthouse`](https://github.com/worxbend/plastic-lighthouse)) | **LED E27 A60** (`Ø60 mm`), **G45**, or vintage **ST64** filament `4W–7W`, `2700K` (LED only — never incandescent!) | `~200–400 ₴` |

<details>
<summary>🛒 Direct search links for Ukrainian stores (Епіцентр · Rozetka · Prom.ua)</summary>

#### G4 (12V / 220V) — Miniature Kit (No Soldering)
- **Патрон G4 керамічний (`Ø8–10 mm`):** [Prom.ua](https://prom.ua/ua/search?search_term=%D0%BF%D0%B0%D1%82%D1%80%D0%BE%D0%BD%20%D0%BA%D0%B5%D1%80%D0%B0%D0%BC%D1%96%D1%87%D0%BD%D0%B8%D0%B9%20G4%20%D0%B7%20%D0%BF%D1%80%D0%BE%D0%B2%D0%BE%D0%B4%D0%BE%D0%BC) · [Rozetka](https://rozetka.com.ua/ua/search/?text=%D0%BF%D0%B0%D1%82%D1%80%D0%BE%D0%BD+G4+%D0%BA%D0%B5%D1%80%D0%B0%D0%BC%D1%96%D1%87%D0%BD%D0%B8%D0%B9) · [Епіцентр](https://epicentrk.ua/ua/search/?q=%D0%BF%D0%B0%D1%82%D1%80%D0%BE%D0%BD+G4)
- **Лампа LED G4 12V (тепла, силікон `Ø10–13 mm`):** [Rozetka](https://rozetka.com.ua/ua/search/?text=%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0+LED+G4+12V+3000K) · [Епіцентр](https://epicentrk.ua/ua/search/?q=%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0+LED+G4+12V) · [Prom.ua](https://prom.ua/ua/search?search_term=%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0%20LED%20G4%2012V%20%D1%81%D0%B8%D0%BB%D1%96%D0%BA%D0%BE%D0%BD%D0%BE%D0%B2%D0%B0%203000K)
- **Лампа LED G4 220V (тепла, капсула):** [Rozetka](https://rozetka.com.ua/ua/search/?text=%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0+LED+G4+220V+3000K) · [Епіцентр](https://epicentrk.ua/ua/search/?q=%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0+LED+G4+220V)
- **Кабель DC 5.5×2.1 з вимикачем (12V):** [Prom.ua](https://prom.ua/ua/search?search_term=%D0%BA%D0%B0%D0%B1%D0%B5%D0%BB%D1%8C%20DC%205.5x2.1%20%D0%B7%20%D0%B2%D0%B8%D0%BC%D0%B8%D0%BA%D0%B0%D1%87%D0%B5%D0%BC) · [Rozetka](https://rozetka.com.ua/ua/search/?text=%D0%BA%D0%B0%D0%B1%D0%B5%D0%BB%D1%8C+DC+5.5x2.1+%D0%B7+%D0%B2%D0%B8%D0%BC%D0%B8%D0%BA%D0%B0%D1%87%D0%B5%D0%BC)
- **Гніздо DC 5.5×2.1 «мама» під гвинти:** [Prom.ua](https://prom.ua/ua/search?search_term=%D1%80%D0%BE%D0%B7%27%D1%94%D0%BC%20DC%205.5x2.1%20%D0%BC%D0%B0%D0%BC%D0%B0%20%D0%BA%D0%BB%D0%B5%D0%BC%D0%BD%D0%B8%D0%BA) · [Rozetka](https://rozetka.com.ua/ua/search/?text=%D1%80%D0%BE%D0%B7%27%D1%94%D0%BC+DC+5.5x2.1+%D0%BC%D0%B0%D0%BC%D0%B0+%D0%BA%D0%BB%D0%B5%D0%BC%D0%BD%D0%B8%D0%BA)

#### G9 / E14 / E27 (220V)
- **Шнур 220В з вилкою і вимикачем:** [Епіцентр](https://epicentrk.ua/ua/search/?q=%D1%88%D0%BD%D1%83%D1%80+%D0%B7+%D0%B2%D0%B8%D0%BB%D0%BA%D0%BE%D1%8E+%D1%96+%D0%B2%D0%B8%D0%BC%D0%B8%D0%BA%D0%B0%D1%87%D0%B5%D0%BC) · [Rozetka](https://rozetka.com.ua/ua/search/?text=%D1%88%D0%BD%D1%83%D1%80+%D0%B7+%D0%B2%D0%B8%D0%BB%D0%BA%D0%BE%D1%8E+%D1%96+%D0%B2%D0%B8%D0%BC%D0%B8%D0%BA%D0%B0%D1%87%D0%B5%D0%BC) · [Prom.ua](https://prom.ua/ua/search?search_term=%D1%88%D0%BD%D1%83%D1%80%20%D0%B7%20%D0%B2%D0%B8%D0%BB%D0%BA%D0%BE%D1%8E%20%D1%96%20%D0%B2%D0%B8%D0%BC%D0%B8%D0%BA%D0%B0%D1%87%D0%B5%D0%BC)
- **Патрон G9 керамічний + лампа G9 3000K:** [Епіцентр G9 патрон](https://epicentrk.ua/ua/search/?q=%D0%BF%D0%B0%D1%82%D1%80%D0%BE%D0%BD+G9) · [Епіцентр G9 LED](https://epicentrk.ua/ua/search/?q=%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0+LED+G9+3000K) · [Rozetka G9 LED](https://rozetka.com.ua/ua/search/?text=LED+%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0+G9+3000K)
- **Патрон E14 зі шнуром + кулька G45:** [Prom.ua E14 шнур](https://prom.ua/ua/search?search_term=%D0%BF%D0%B0%D1%82%D1%80%D0%BE%D0%BD%20E14%20%D0%B7%20%D0%BF%D1%80%D0%BE%D0%B2%D0%BE%D0%B4%D0%BE%D0%BC%20%D1%96%20%D0%B2%D0%B8%D0%BC%D0%B8%D0%BA%D0%B0%D1%87%D0%B5%D0%BC) · [Rozetka G45 E14](https://rozetka.com.ua/ua/search/?text=%D1%84%D1%96%D0%BB%D0%B0%D0%BC%D0%B5%D0%BD%D1%82%D0%BD%D0%B0+%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0+G45+E14+%D1%82%D0%B5%D0%BF%D0%BB%D0%B0) · [Епіцентр G45 E14](https://epicentrk.ua/ua/search/?q=%D0%BB%D0%B0%D0%BC%D0%BF%D0%B0+LED+%D1%84%D1%96%D0%BB%D0%B0%D0%BC%D0%B5%D0%BD%D1%82%D0%BD%D0%B0+G45+E14)
- **Прохідні клемники WAGO 221-2411 (без паяння):** [Prom.ua](https://prom.ua/ua/search?search_term=WAGO%20221-2411) · [Rozetka](https://rozetka.com.ua/ua/search/?text=WAGO+221-2411)

**No-solder wiring quick reference:**
```
12V G4:  [12V PSU or USB→12V] ─► [DC 5.5×2.1 switch cable] ─► [DC screw jack] ─► [G4 ceramic] ─► [G4 12V LED]
220V:    [220V plug + switch cord] ─► [2× WAGO 221-2411] ─► [G4 / G9 ceramic] ─► [G4/G9 220V LED]
```

</details>

---

## Print Settings (Bambu Lab A1 mini)

| Setting | Lower Body / Single-Piece | Upper Torso (E27 / E14) | Fit Test & Pins |
|---|---|---|---|
| Material | **PETG** *(PLA ok for 12V G4)* | PETG or PLA | Match lower body material |
| Layer height | `0.20 mm` *(or `0.16 mm` for sculpted abs)* | `0.16–0.20 mm` | `0.20 mm` |
| Walls | 3–4 (`1.2–1.6 mm`) | 3 | 3–4 |
| Infill | 10–15% Gyroid | 10–15% Gyroid | 20% |
| Supports | **Tree (organic)**, build plate + inside bore | Tree under elbows & beard | Minimal / none |

### Assembly (5 Easy Steps to Enlightenment)

1. **Print `fit_test.stl` first.** Yes, really. Tilted circular bores droop a hair at the top arch, so each test strip gives you 3–4 diameters at the exact **27.7°** angle (count the front notches from tightest to loosest):
   - **E27:** `Ø36.9 / Ø37.2 / Ø37.5 mm` *(1–3 notches)*
   - **E14:** `Ø26.2 / Ø27.2 / Ø28.2 / Ø28.6 mm` *(1–4 notches)*
   - **G9:** `Ø17.2 / Ø18.2 / Ø18.8 / Ø19.5 mm` *(1–4 notches)*
   - **G4:** `Ø9.2 / Ø9.7 / Ø10.2 / Ø10.8 mm` *(1–4 notches)*
2. If your socket prefers a different notch, tweak `SOCKET_D` or `HOLE_CLEAR` in the matching `build_lamp*.py` script and re-run.
3. Print your statue part(s) — every split piece is already oriented flat on its cut face on `Z = 0`.
4. For **E27 / E14**, drop in the chamfered dowel pins (`part*_pins.stl`) with CA glue or epoxy so he doesn't lose his torso mid-conversation.
5. Route the cord cleanly out the back between his feet, seat the socket snugly in the sleeve, screw in a **cool LED bulb**, flip the switch, and admire your life choices.

---

## Renders & Technical Cutaways

### True-to-Scale Lineup (Light Background)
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
<summary>🔍 Before the surgery: original unmodified 150 mm AI sculpture</summary>

![Original source sculpture views](docs/original_views.png)

</details>

---

## Customize & Regenerate

Every dimension lives right at the top of each script (`SCALE`, `SOCKET_D`, `HOLE_CLEAR`, `SLEEVE_WALL`, `PITCH_DEG`, `BOTTOM_TRIM`, `Z_SPLIT`, `Y_SPLIT`). No GUI clicking, no Blender crashes on 4.9M triangles:

```bash
uv run --with manifold3d --with numpy python3 build_lamp.py       # E27 -> stl/
uv run --with manifold3d --with numpy python3 build_lamp_e14.py   # E14 -> stl_e14/
uv run --with manifold3d --with numpy python3 build_lamp_g9.py    # G9  -> stl_g9/
uv run --with manifold3d --with numpy python3 build_lamp_g4.py    # G4  -> stl_g4/
```

> **Source mesh note:** The raw 234 MB binary STL (`man statue 3d model.stl`) is git-ignored locally to respect GitHub's 100 MB git ceiling and is archived directly in [GitHub Release `v1.0.0`](https://github.com/worxbend/man-lamp/releases/tag/v1.0.0) alongside the 59 MB `.3mf` mesh.

---

### Safety Disclaimer (Seriously Though)
- Use **cool LED bulbs only** — never halogen or incandescent bulbs inside 3D-printed plastics.
- Print **220V mains versions (E27 / E14 / G9) in PETG** (or ABS/ASA), not PLA.
- Ensure proper strain relief and insulated connections (WAGO / heatshrink) on any mains wiring. Nobody wants a shocking experience from a lamp shaped like this.

---

<sub>Engineered with way too much rigor in Python + <a href="https://github.com/elalish/manifold">manifold3d</a> · Sized for Bambu Lab A1 mini · E27 socket spec borrowed from <a href="https://github.com/worxbend/plastic-lighthouse">plastic-lighthouse</a></sub>
