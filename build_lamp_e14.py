"""
Man Lamp (E14 Edition) — scaled kneeling statue modified for a standard E14 socket
(Ø28.0 mm threaded / Ø26–27 mm smooth), pre-leveled and split into just 2 body parts
for printing on a Bambu Lab A1 mini (180 x 180 x 180 mm).

This is a separate copy alongside build_lamp.py (E27) and writes into stl_e14/.

Outputs (in stl_e14/):
  fit_test.stl       – 4 tilted bores at exact 27.7° print angle:
                       1 notch = Ø26.2 (slim smooth E14)
                       2 notches = Ø27.2 (standard smooth E14)
                       3 notches = Ø28.2 (nominal threaded E14, default)
                       4 notches = Ø28.6 (loose threaded E14)
  part1_lower.stl    – complete lower body (knees, feet, thighs, pelvis + E14 sleeve; print in PETG!)
  part2_upper.stl    – waist, torso, arms, head (fits 180³ bed)
  part3_pins.stl     – 2x Ø8 mm alignment dowel pins for the waist joint
  full_assembled.stl – complete unsplit model (for inspection or larger printers)

Usage:
  uv run --with manifold3d --with numpy python3 build_lamp_e14.py
"""

import math
import os
import struct
import time

import numpy as np
from manifold3d import Manifold, Mesh

# ---------------------------------------------------------------- parameters
SOURCE_STL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "man statue 3d model.stl")
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stl_e14")

# Scale & leveling:
# At 1.78x, sculpted ~15.8 mm socket -> ~28.1 mm (1:1 match for E14 Ø28 mm),
# and full XY footprint is 138 x 154 mm -> fits A1 mini 180x180 bed in ONLY 2 parts (no ankle cut!).
SCALE = 1.78
PITCH_DEG = -2.65        # tilts slightly back so both knees AND feet sit level on Z=0
BOTTOM_TRIM = 1.0        # trims bottom 1.0 mm flat for stable bed adhesion
SIMPLIFY_TOL = 0.03      # mesh simplification tolerance in 1x mm (~306k tris, crisp detail)

# E14 socket parameters (change SOCKET_D after checking stl_e14/fit_test.stl:
# typical smooth E14 = 26.0–27.0 mm, threaded E14 = 28.0 mm)
SOCKET_D = 28.0          # outer diameter of the E14 socket body
HOLE_CLEAR = 0.2         # sleeve bore = SOCKET_D + HOLE_CLEAR (28.2 mm)
HOLE_D = SOCKET_D + HOLE_CLEAR
SLEEVE_WALL = 2.4        # wall thickness around the socket (OD = 33.0 mm)
SLEEVE_OD = HOLE_D + 2 * SLEEVE_WALL
CHAMFER = 1.0            # lead-in chamfer at front and rear of the E14 bore

# Sculpted lamp axis in original 1x coordinates (before pitch & scale):
ORIG_REAR = (0.0, 9.9, 19.6)
ORIG_TIP = (0.0, -44.7, 45.1)
SOCKET_FRONT_T_1X = 21.5   # axial position (1x mm from rear) where real E14 socket front sits
SLEEVE_REAR_T_1X = -1.5    # rear end of clean sleeve (exits under pelvis between shins)

# A1 mini build volume & single horizontal waist split (in final scaled mm)
BED_MAX = 180.0
Z_SPLIT = 132.0            # horizontal split at waist (both halves ~132 mm tall <= 180 mm)

# Alignment dowel pins for the waist joint (separate printed pins so both cut faces lie flat on bed)
WAIST_PIN_D = 8.0
WAIST_HOLE_D = 8.4
WAIST_PIN_HALF_L = 9.5
WAIST_PIN_XY = [(-22.0, 14.0), (22.0, 14.0)]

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
        fh.write(b"man-lamp-e14".ljust(80, b" "))
        fh.write(np.uint32(len(f)).tobytes())
        fh.write(data.tobytes())


def drop_to_bed(m: Manifold) -> Manifold:
    """Center X/Y near origin and place Z_min on Z = 0."""
    bb = m.bounding_box()
    cx = 0.5 * (bb[0] + bb[3])
    cy = 0.5 * (bb[1] + bb[4])
    return m.translate([-cx, -cy, -bb[2]])


def report_and_save(name: str, m: Manifold, check_bed: bool = True) -> None:
    assert m.status().name == "NoError", f"{name} invalid manifold: {m.status()}"
    bb = m.bounding_box()
    sx, sy, sz = bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2]
    if check_bed:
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
def build_full_lamp(base_1x: Manifold):
    """Level, scale, remove sculpted lamp, and integrate clean E14 sleeve."""
    leveled_1x = base_1x.rotate([PITCH_DEG, 0.0, 0.0])
    z0_1x = leveled_1x.bounding_box()[2]

    statue = leveled_1x.translate([0.0, 0.0, -z0_1x]).scale([SCALE, SCALE, SCALE])
    statue = statue.translate([0.0, 0.0, -BOTTOM_TRIM])
    bed_cut = Manifold.cube([500.0, 500.0, 50.0]).translate([-250.0, -250.0, -50.0])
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
        f"E14 Lamp axis: elev={elev_deg:.2f} deg | sleeve len={sleeve_len:.1f} mm | "
        f"bore=Ø{HOLE_D:.1f} mm | sleeve OD=Ø{SLEEVE_OD:.1f} mm"
    )

    # 1) Remove old sculpted bulb forward of t_front (cone from sleeve OD widening forward)
    bulb_r_front = SLEEVE_OD / 2.0 + 0.3
    bulb_r_wide = 12.8 * SCALE
    bulb_eraser = (
        Manifold.cylinder(14.0, bulb_r_front, bulb_r_wide, SEG).translate([0.0, 0.0, t_front - 0.5])
        + Manifold.cylinder(48.0 * SCALE, bulb_r_wide, bulb_r_wide, SEG).translate(
            [0.0, 0.0, t_front + 13.0]
        )
    )
    # Remove underside sculpted ribbed socket remnants without carving upward into pelvis
    rib_eraser = (
        Manifold.cylinder(sleeve_len + 10.0, SLEEVE_OD / 2.0 + 1.0, SLEEVE_OD / 2.0 + 1.0, SEG)
        .translate([0.0, -3.5, t_rear - 5.0])
    )
    cleaned = statue - on_axis(bulb_eraser) - on_axis(rib_eraser)

    # 2) Add clean structural cylindrical sleeve (OD = 33.0 mm, wall = 2.4 mm) for E14 socket
    sleeve = Manifold.cylinder(sleeve_len, SLEEVE_OD / 2.0, SLEEVE_OD / 2.0, SEG).translate(
        [0.0, 0.0, t_rear]
    )
    body = cleaned + on_axis(sleeve)

    # 3) Subtract E14 through-bore + lead-in chamfers on both ends
    bore = Manifold.cylinder(sleeve_len + 50.0, HOLE_D / 2.0, HOLE_D / 2.0, SEG).translate(
        [0.0, 0.0, t_rear - 25.0]
    )
    front_chamfer = Manifold.cylinder(
        CHAMFER + 0.5, HOLE_D / 2.0, HOLE_D / 2.0 + CHAMFER + 0.5, SEG
    ).translate([0.0, 0.0, t_front - CHAMFER])
    rear_chamfer = Manifold.cylinder(
        CHAMFER + 0.5, HOLE_D / 2.0 + CHAMFER + 0.5, HOLE_D / 2.0, SEG
    ).translate([0.0, 0.0, t_rear - 0.5])

    body = body - on_axis(bore) - on_axis(front_chamfer) - on_axis(rear_chamfer) - bed_cut

    comps = body.decompose()
    if len(comps) > 1:
        vols = sorted([c.volume() / 1000.0 for c in comps], reverse=True)
        print(f"  Dropped {len(comps)-1} tiny detached sliver(s): {[round(v, 4) for v in vols[1:]]} cm3")
        body = max(comps, key=lambda c: c.volume())

    # Dummy E14 socket (Ø28 x 45 mm) + G45/P45 mini globe bulb (Ø45 mm, ~75 mm total) for preview
    dummy_sock = Manifold.cylinder(45.0, SOCKET_D / 2.0, SOCKET_D / 2.0, 96).translate(
        [0.0, 0.0, t_front - 45.0]
    )
    dummy_neck = Manifold.cylinder(28.0, 10.0, 21.0, 96).translate([0.0, 0.0, t_front])
    dummy_globe = Manifold.sphere(22.5, 96).translate([0.0, 0.0, t_front + 42.0])
    dummy_lamp = on_axis(dummy_sock + dummy_neck + dummy_globe)

    return body, dummy_lamp, elev_deg


def split_for_a1_mini(full: Manifold):
    """Split E14 model into ONLY 2 body parts (single waist cut) + 2 alignment dowel pins."""
    big = 500.0
    upper_box = Manifold.cube([big, big, big]).translate([-big / 2, -big / 2, Z_SPLIT])
    lower_box = Manifold.cube([big, big, big]).translate([-big / 2, -big / 2, Z_SPLIT - big])

    upper = full ^ upper_box
    lower = full ^ lower_box

    for x, y in WAIST_PIN_XY:
        hole = Manifold.cylinder(
            2 * (WAIST_PIN_HALF_L + 1.0), WAIST_HOLE_D / 2.0, WAIST_HOLE_D / 2.0, 64
        ).translate([x, y, Z_SPLIT - (WAIST_PIN_HALF_L + 1.0)])
        upper = upper - hole
        lower = lower - hole

    part1_lower = drop_to_bed(lower)
    part2_upper = drop_to_bed(upper)

    def pin(d, length):
        c = 0.8
        b = Manifold.cylinder(length - 2 * c, d / 2.0, d / 2.0, 48).translate([0, 0, c])
        bot = Manifold.cylinder(c, d / 2.0 - c, d / 2.0, 48)
        top = Manifold.cylinder(c, d / 2.0, d / 2.0 - c, 48).translate([0, 0, length - c])
        return bot + b + top

    pins = (
        pin(WAIST_PIN_D, 2 * WAIST_PIN_HALF_L - 0.6).translate([-10, 0, 0])
        + pin(WAIST_PIN_D, 2 * WAIST_PIN_HALF_L - 0.6).translate([10, 0, 0])
    )
    part3_pins = drop_to_bed(pins)
    return part1_lower, part2_upper, part3_pins


def build_tilted_fit_test(elev_deg: float) -> Manifold:
    """
    Test strip with 4 tilted E14 sleeves at exact 27.7° print angle covering common E14 sockets:
      1 notch  = Ø26.2 mm (slim smooth E14)
      2 notches = Ø27.2 mm (standard smooth E14)
      3 notches = Ø28.2 mm (nominal threaded E14, default in this script)
      4 notches = Ø28.6 mm (loose threaded E14)
    """
    test_bores = [26.2, 27.2, 28.2, 28.6]
    max_od = max(test_bores) + 2 * SLEEVE_WALL
    pitch = max_od + 6.0
    base_h = 3.0
    sleeve_h = 20.0
    z_ctr = 22.0
    rot_x = 90.0 - elev_deg

    n = len(test_bores)
    base = Manifold.cube([n * pitch, 46.0, base_h]).translate([-0.5 * n * pitch, -23.0, 0.0])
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
        cradle = Manifold.cube([od, 32.0, z_ctr]).translate([x - od / 2.0, -16.0, 0.0])
        part = part + cyl_out + cradle

    for i, d in enumerate(test_bores):
        x = (i - (n - 1) / 2.0) * pitch
        bore = (
            Manifold.cylinder(sleeve_h + 45.0, d / 2.0, d / 2.0, 96)
            .translate([0, 0, -(sleeve_h + 45.0) / 2.0])
            .rotate([rot_x, 0, 0])
            .translate([x, 0.0, z_ctr])
        )
        part = part - bore
        # Front edge notches: 1, 2, 3, 4
        span = (i) * 3.5
        for k in range(i + 1):
            nx = x - span / 2.0 + k * 3.5
            notch = Manifold.cube([1.8, 5.0, base_h + 2.0]).translate([nx - 0.9, -23.5, -1.0])
            part = part - notch

    part = part - Manifold.cube([400.0, 400.0, 100.0]).translate([-200.0, -200.0, -100.0])
    return drop_to_bed(part)


def main():
    t0 = time.time()
    os.makedirs(OUT_DIR, exist_ok=True)

    print(f"Loading {SOURCE_STL}...")
    base = load_stl_manifold(SOURCE_STL)
    print(f"  Raw mesh: {base.num_tri()} tris ({time.time() - t0:.1f}s)")

    t1 = time.time()
    base = base.simplify(SIMPLIFY_TOL)
    print(f"  Simplified (tol={SIMPLIFY_TOL} mm): {base.num_tri()} tris ({time.time() - t1:.1f}s)")

    print("\nBuilding E14 lamp statue...")
    full, dummy_lamp, elev_deg = build_full_lamp(base)

    print("\nSplitting for Bambu Lab A1 mini (180 x 180 x 180 mm)...")
    p1, p2, p3 = split_for_a1_mini(full)
    fit = build_tilted_fit_test(elev_deg)

    print(f"\nExporting E14 STLs to {OUT_DIR}:")
    report_and_save("fit_test.stl", fit, check_bed=True)
    report_and_save("part1_lower.stl", p1, check_bed=True)
    report_and_save("part2_upper.stl", p2, check_bed=True)
    report_and_save("part3_pins.stl", p3, check_bed=True)
    report_and_save("full_assembled.stl", drop_to_bed(full), check_bed=False)

    dummy_out = os.environ.get("DUMMY_LAMP_OUT")
    if dummy_out:
        bb = full.bounding_box()
        cx = 0.5 * (bb[0] + bb[3])
        cy = 0.5 * (bb[1] + bb[4])
        write_stl(dummy_lamp.translate([-cx, -cy, -bb[2]]), dummy_out)

    print(f"\nDone in {time.time() - t0:.1f}s. All E14 A1 mini parts verified <= {BED_MAX:.0f} mm.")


if __name__ == "__main__":
    main()
