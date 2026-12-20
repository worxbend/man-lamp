# Man Lamp

Printable kneeling-statue lamp adapted for real lamp sockets (**E27**, **E14**, **G9**, and **G4**) with leveled bases, clean structural socket sleeves, tilted fit tests, and Bambu Lab A1 mini (`180 × 180 × 180 mm`) build-volume verification.

![Scale comparison: E27 vs E14 vs G9 vs G4](preview_lineup.png)

Every variant is generated parametrically in Python with [`manifold3d`](https://github.com/elalish/manifold) from the same base sculpture, replacing the AI-sculpted bulb with a clean cylindrical through-sleeve at the original **27.7°** angle (with cord exit between the feet) and leveling both knees and feet onto `Z = 0`.

---

## Variants at a Glance (Bambu Lab A1 mini — `180 × 180 × 180 mm`)

| Variant | Socket Ø (Bore) | Scale | Assembled Size (mm) | Volume | A1 mini Parts | Recommended Material | Script / Folder |
|---|---:|---:|---:|---:|---|---|---|
| **E27** | `37.0 mm` (`Ø37.2`) | `2.28×` | `177 × 197 × 337` | `2,709 cm³` | 4 body parts + pins | **PETG** (lower) | [`build_lamp.py`](build_lamp.py) / [`stl/`](stl) |
| **E14** | `28.0 mm` (`Ø28.2`) | `1.78×` | `138 × 154 × 263` | `1,290 cm³` | **2 body parts** + pins | **PETG** (lower) | [`build_lamp_e14.py`](build_lamp_e14.py) / [`stl_e14/`](stl_e14) |
| **G9** | `18.0 mm` (`Ø18.2`) | `1.20×` | `93 × 104 × 177` | `396 cm³` | **1 single piece** | **PETG** (220V LED) | [`build_lamp_g9.py`](build_lamp_g9.py) / [`stl_g9/`](stl_g9) |
| **G4** | `10.0 mm` (`Ø10.2`) | `1.00×` | `78 × 86 × 148` | `230 cm³` | **1 single piece** | **PLA or PETG** (12V LED) | [`build_lamp_g4.py`](build_lamp_g4.py) / [`stl_g4/`](stl_g4) |

> **Print `fit_test.stl` first!** Each variant includes a small tilted test strip printed at the exact **27.7°** sleeve angle with 3–4 bore sizes (marked by front notches) so you can verify exact friction fit for your specific socket before printing the statue.

---

## Renders & Cutaways

### E27 (`2.28×`, 337 mm — 4 parts + pins)
Socket parameters match [`worxbend/plastic-lighthouse`](https://github.com/worxbend/plastic-lighthouse) (`SOCKET_D = 37.0 mm`, `HOLE_D = 37.2 mm`, sleeve OD `42.0 mm`, wall `2.4 mm`).

![E27 render and cutaway](preview.png)

### E14 (`1.78×`, 263 mm — 2 parts + pins)
Fits standard threaded/smooth E14 sockets (`Ø26–28 mm`, e.g., IKEA STRÅLA cord set) in just two halves (no ankle cuts).

![E14 render and cutaway](preview_e14.png)

### G9 (`1.20×`, 177 mm — single-piece A1 mini print)
Fits standard 220V ceramic G9 bi-pin lamp holders (`Ø18.0 mm`, `HOLE_D = 18.2 mm`) as one unbroken print.

![G9 render and cutaway](preview_g9.png)

### G4 (`1.00×`, 148 mm — single-piece compact 12V print)
Fits miniature 12V ceramic G4 bi-pin sockets (`Ø10.0 mm`, `HOLE_D = 10.2 mm`) at original 1:1 statue size.

![G4 render and cutaway](preview_g4.png)

---

## Print Settings (Bambu Lab A1 mini)

- **Material:** **PETG** for 220V mains variants (**E27**, **E14**, **G9**); **PLA or PETG** for low-voltage 12V **G4** LED.
- **Walls / Infill:** 3–4 walls (`1.2–1.6 mm`), 10–15% Gyroid infill, `0.20 mm` layer height (`0.12–0.16 mm` for smoother surface detail).
- **Supports:** Tree (organic) supports on build plate + inside the tilted socket bore (pops out cleanly).
- **Orientation:** All split parts are already oriented flat on `Z = 0` on their cut faces with separate dowel pins (no protruding pegs).

---

## Regenerating / Tuning Fit

If your socket fits a tighter or looser bore on `fit_test.stl`, edit `SOCKET_D` or `HOLE_CLEAR` at the top of the corresponding script and regenerate (requires [`uv`](https://docs.astral.sh/uv/) and `man statue 3d model.stl` locally):

```bash
uv run --with manifold3d --with numpy python3 build_lamp.py       # E27 -> stl/
uv run --with manifold3d --with numpy python3 build_lamp_e14.py   # E14 -> stl_e14/
uv run --with manifold3d --with numpy python3 build_lamp_g9.py    # G9  -> stl_g9/
uv run --with manifold3d --with numpy python3 build_lamp_g4.py    # G4  -> stl_g4/
```
