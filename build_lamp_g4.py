"""
Man Lamp (G4 Edition) — original 1.00x (148 mm tall) kneeling statue modified for a
miniature 12V ceramic G4 bi-pin socket (Ø10.0 mm), printable as ONE COMPACT PIECE on a
Bambu Lab A1 mini (even in PLA, since 12V G4 LED bulbs run cool and touch-safe).

Outputs (in stl_g4/):
  fit_test.stl    – 4 tilted bores at exact 27.7° print angle:
                    1 notch  = Ø9.2 mm  (slim Ø9 mm G4 ceramic)
                    2 notches = Ø9.7 mm  (Ø9.5 mm G4 ceramic)
                    3 notches = Ø10.2 mm (standard Ø10.0 mm G4 ceramic, default)
                    4 notches = Ø10.8 mm (silicone / loose G4 socket)
  man_lamp_g4.stl – complete single-piece statue with Ø10.2 mm G4 sleeve (78 x 86 x 148 mm)

Usage:
  uv run --with manifold3d --with numpy python3 build_lamp_g4.py
"""

import math
import os
import struct
import time

import numpy as np
from manifold3d import Manifold, Mesh

# ---------------------------------------------------------------- parameters
SOURCE_STL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "man statue 3d model.stl")
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stl_g4")

# At 1.00x, sleeve OD = 15.0 mm matches the original sculpted ~15.5 mm socket 1:1,
# and the entire statue is 78 x 86 x 148 mm -> compact single-piece A1 mini print!
SCALE = 1.00
PITCH_DEG = -2.65        # levels knees and feet onto Z = 0
BOTTOM_TRIM = 0.7        # trims bottom 0.7 mm flat for stable bed contact
SIMPLIFY_TOL = 0.03      # mesh simplification tolerance in 1x mm (~306k tris)

# G4 ceramic socket parameters (adjust SOCKET_D after testing stl_g4/fit_test.stl)
SOCKET_D = 10.0          # outer diameter of standard ceramic G4 lamp holder (9–10 mm)
HOLE_CLEAR = 0.2         # sleeve bore = SOCKET_D + HOLE_CLEAR (10.2 mm)
HOLE_D = SOCKET_D + HOLE_CLEAR
SLEEVE_WALL = 2.4        # sleeve wall thickness (OD = 15.0 mm)
SLEEVE_OD = HOLE_D + 2 * SLEEVE_WALL
CHAMFER = 0.6            # lead-in chamfer on both ends of the bore

ORIG_REAR = (0.0, 9.9, 19.6)
ORIG_TIP = (0.0, -44.7, 45.1)
SOCKET_FRONT_T_1X = 21.5
SLEEVE_REAR_T_1X = -1.5

BED_MAX = 180.0
SEG = 128


# ---------------------------------------------------------------- helpers
def load_stl_manifold(path: str) -> Manifold:
    with open(path, "rb") as f:
        f.seek(80)
        n = struct.unpack("<I", f.read(4))[0]
        dt = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
        data = np.frombuffer(f.read(n * 50), dtype=dt)
    verts_flat = data["v"].reshape(-1, 3)
    v_view = np.ascontiguousarray(verts_flat).view(np.dtype((np.void, 12))).ravel()
    _, idx, inv = np.unique(v_view, return_index=True, return_inverse=True)
    uniq_v = verts_flat[idx].astype(np.float32)
    tri_i = inv.reshape(-1, 3).astype(np.uint32)
    mesh = Mesh(vert_properties=uniq_v, tri_verts=tri_i)
    mesh.merge()
    return Manifold(mesh)


def write_stl(m: Manifold, path: str) -> None:
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3].astype(np.float32)
    f = np.asarray(mesh.tri_verts, dtype=np.int64)
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    data = np.zeros(len(f), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    data["n"], data["v"] = n, tri
    with open(path, "wb") as fh:
        fh.write(b"man-lamp-g4".ljust(80, b" "))
        fh.write(np.uint32(len(f)).tobytes())
        fh.write(data.tobytes())


def drop_to_bed(m: Manifold) -> Manifold:
    bb = m.bounding_box()
    return m.translate([-0.5 * (bb[0] + bb[3]), -0.5 * (bb[1] + bb[4]), -bb[2]])


def report_and_save(name: str, m: Manifold) -> None:
    assert m.status().name == "NoError", f"{name} invalid manifold: {m.status()}"
    bb = m.bounding_box()
    sx, sy, sz = bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2]
    assert sx <= BED_MAX and sy <= BED_MAX and sz <= BED_MAX, (
        f"{name} exceeds A1 mini {BED_MAX}mm cube: {sx:.1f} x {sy:.1f} x {sz:.1f} mm"
    )
    out_path = os.path.join(OUT_DIR, name)
    write_stl(m, out_path)
    print(
        f"  {name:22s} {sx:6.1f} x {sy:6.1f} x {sz:6.1f} mm | "
        f"vol {m.volume()/1000:6.1f} cm3 | tris {m.num_tri():7d}"
    )


def xform_1x_point(pt, pitch_deg: float, z0_1x: float, scale: float, bottom_trim: float):
    x, y, z = pt
    rad = math.radians(pitch_deg)
    y2 = y * math.cos(rad) - z * math.sin(rad)
    z2 = y * math.sin(rad) + z * math.cos(rad) - z0_1x
    return (x * scale, y2 * scale, z2 * scale - bottom_trim)


# ---------------------------------------------------------------- geometry builders
def build_lamp(base_1x: Manifold):
    leveled_1x = base_1x.rotate([PITCH_DEG, 0.0, 0.0])
    z0_1x = leveled_1x.bounding_box()[2]

    statue = leveled_1x.translate([0.0, 0.0, -z0_1x]).scale([SCALE, SCALE, SCALE])
    statue = statue.translate([0.0, 0.0, -BOTTOM_TRIM])
    bed_cut = Manifold.cube([400.0, 400.0, 50.0]).translate([-200.0, -200.0, -50.0])
    statue = statue - bed_cut

    p_rear = xform_1x_point(ORIG_REAR, PITCH_DEG, z0_1x, SCALE, BOTTOM_TRIM)
    p_tip = xform_1x_point(ORIG_TIP, PITCH_DEG, z0_1x, SCALE, BOTTOM_TRIM)
    dy = p_tip[1] - p_rear[1]
    dz = p_tip[2] - p_rear[2]
    elev_deg = math.degrees(math.atan2(dz, -dy))
    rot_x = 90.0 - elev_deg

    def on_axis(obj: Manifold) -> Manifold:
        return obj.rotate([rot_x, 0.0, 0.0]).translate(list(p_rear))

    t_front = SOCKET_FRONT_T_1X * SCALE
    t_rear = SLEEVE_REAR_T_1X * SCALE
    sleeve_len = t_front - t_rear
    print(
        f"G4 Lamp axis: elev={elev_deg:.2f} deg | sleeve len={sleeve_len:.1f} mm | "
        f"bore=Ø{HOLE_D:.1f} mm | sleeve OD=Ø{SLEEVE_OD:.1f} mm"
    )

    # 1) Remove old sculpted bulb forward of t_front + underside sculpted socket ribs
    #    (at 1.0x the old ribbed socket is ~16.5 mm wide, slightly wider than 15 mm sleeve OD,
    #    so clear an ~18 mm cylinder around the old ribbed section before unioning the 15 mm sleeve)
    bulb_r_front = 9.0 * SCALE
    bulb_r_wide = 12.8 * SCALE
    bulb_eraser = (
        Manifold.cylinder(8.0, bulb_r_front, bulb_r_wide, SEG).translate([0.0, 0.0, t_front - 0.5])
        + Manifold.cylinder(48.0 * SCALE, bulb_r_wide, bulb_r_wide, SEG).translate(
            [0.0, 0.0, t_front + 7.0]
        )
    )
    rib_eraser = Manifold.cylinder(sleeve_len + 8.0, 9.2, 9.2, SEG).translate(
        [0.0, -2.5, t_rear - 4.0]
    )
    cleaned = statue - on_axis(bulb_eraser) - on_axis(rib_eraser)

    # 2) Add clean structural cylindrical sleeve (OD 15.0 mm) for G4 ceramic socket
    sleeve = Manifold.cylinder(sleeve_len, SLEEVE_OD / 2.0, SLEEVE_OD / 2.0, SEG).translate(
        [0.0, 0.0, t_rear]
    )
    body = cleaned + on_axis(sleeve)

    # 3) Subtract G4 through-bore + lead-in chamfers
    bore = Manifold.cylinder(sleeve_len + 32.0, HOLE_D / 2.0, HOLE_D / 2.0, SEG).translate(
        [0.0, 0.0, t_rear - 16.0]
    )
    front_chamfer = Manifold.cylinder(
        CHAMFER + 0.3, HOLE_D / 2.0, HOLE_D / 2.0 + CHAMFER + 0.3, SEG
    ).translate([0.0, 0.0, t_front - CHAMFER])
    rear_chamfer = Manifold.cylinder(
        CHAMFER + 0.3, HOLE_D / 2.0 + CHAMFER + 0.3, HOLE_D / 2.0, SEG
    ).translate([0.0, 0.0, t_rear - 0.3])

    body = body - on_axis(bore) - on_axis(front_chamfer) - on_axis(rear_chamfer) - bed_cut

    comps = body.decompose()
    if len(comps) > 1:
        body = max(comps, key=lambda c: c.volume())

    # Dummy G4 ceramic socket (Ø10 x 16 mm) + G4 LED capsule bulb (Ø11 x 30 mm) for preview
    dummy_sock = Manifold.cylinder(16.0, SOCKET_D / 2.0, SOCKET_D / 2.0, 96).translate(
        [0.0, 0.0, t_front - 16.0]
    )
    dummy_bulb = (
        Manifold.cylinder(22.0, 5.2, 5.8, 96).translate([0.0, 0.0, t_front])
        + Manifold.sphere(5.8, 96).translate([0.0, 0.0, t_front + 22.0])
    )
    dummy_lamp = on_axis(dummy_sock + dummy_bulb)
    return body, dummy_lamp, elev_deg


def build_tilted_fit_test(elev_deg: float) -> Manifold:
    """4 tilted G4 sleeves at 27.7°: Ø9.2 / Ø9.7 / Ø10.2 / Ø10.8 mm (1..4 notches)."""
    test_bores = [9.2, 9.7, 10.2, 10.8]
    max_od = max(test_bores) + 2 * SLEEVE_WALL
    pitch = max_od + 6.0
    base_h = 3.0
    sleeve_h = 16.0
    z_ctr = max_od / 2.0 + 6.0
    rot_x = 90.0 - elev_deg

    n = len(test_bores)
    base = Manifold.cube([n * pitch, 32.0, base_h]).translate([-0.5 * n * pitch, -16.0, 0.0])
    part = base
    for i, d in enumerate(test_bores):
        x = (i - (n - 1) / 2.0) * pitch
        od = d + 2 * SLEEVE_WALL
        cyl_out = (
            Manifold.cylinder(sleeve_h, od / 2.0, od / 2.0, 96)
            .translate([0, 0, -sleeve_h / 2.0])
            .rotate([rot_x, 0, 0])
            .translate([x, 0.0, z_ctr])
        )
        cradle = Manifold.cube([od, 18.0, z_ctr]).translate([x - od / 2.0, -9.0, 0.0])
        part = part + cyl_out + cradle

    for i, d in enumerate(test_bores):
        x = (i - (n - 1) / 2.0) * pitch
        bore_len = sleeve_h + 10.0
        bore = (
            Manifold.cylinder(bore_len, d / 2.0, d / 2.0, 96)
            .translate([0, 0, -bore_len / 2.0])
            .rotate([rot_x, 0, 0])
            .translate([x, 0.0, z_ctr])
        )
        part = part - bore
        span = i * 2.8
        for k in range(i + 1):
            nx = x - span / 2.0 + k * 2.8
            notch = Manifold.cube([1.4, 4.0, base_h + 2.0]).translate([nx - 0.7, -16.5, -1.0])
            part = part - notch

    part = part - Manifold.cube([300.0, 300.0, 80.0]).translate([-150.0, -150.0, -80.0])
    return drop_to_bed(part)


def main():
    t0 = time.time()
    os.makedirs(OUT_DIR, exist_ok=True)

    print(f"Loading {SOURCE_STL}...")
    base = load_stl_manifold(SOURCE_STL).simplify(SIMPLIFY_TOL)
    print(f"  Simplified mesh: {base.num_tri()} tris ({time.time() - t0:.1f}s)")

    full, dummy_lamp, elev_deg = build_lamp(base)
    fit = build_tilted_fit_test(elev_deg)

    print(f"\nExporting G4 STLs to {OUT_DIR}:")
    report_and_save("fit_test.stl", fit)
    report_and_save("man_lamp_g4.stl", drop_to_bed(full))

    dummy_out = os.environ.get("DUMMY_LAMP_OUT")
    if dummy_out:
        bb = full.bounding_box()
        write_stl(
            dummy_lamp.translate([-0.5 * (bb[0] + bb[3]), -0.5 * (bb[1] + bb[4]), -bb[2]]),
            dummy_out,
        )

    print(f"\nDone in {time.time() - t0:.1f}s. Single-piece G4 verified <= {BED_MAX:.0f} mm.")


if __name__ == "__main__":
    main()
