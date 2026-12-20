"""
Man Lamp — scaled kneeling statue modified for a real E27 socket (Ø37.0 mm),
pre-leveled and split for printing on a Bambu Lab A1 mini (180 x 180 x 180 mm).

Socket dimensions match worxbend/plastic-lighthouse (softbox.py):
  SOCKET_D   = 37.0 mm  (outer diameter of the E27 socket body)
  HOLE_CLEAR =  0.2 mm  (bore = Ø37.2 mm; verify with stl/fit_test.stl first!)
  TUBE_WALL  =  2.4 mm  (minimum wall around the E27 socket -> sleeve OD Ø42.0 mm)

Outputs (in stl/):
  fit_test.stl          – 3 tilted bores (Ø36.9 / Ø37.2 / Ø37.5) at exact 27.7° print angle
  part1_lower_main.stl  – knees, thighs, pelvis + intact E27 socket sleeve (print in PETG!)
  part2_upper_torso.stl – waist, torso, arms, head (fits 180³ bed)
  part3_feet_left.stl   – left ankle/foot (pins onto part1)
  part3_feet_right.stl  – right ankle/foot (pins onto part1)
  part4_pins.stl        – alignment dowel pins (2x Ø8 waist + 2x Ø6 ankle)
  full_assembled.stl    – complete unsplit model (for inspection or larger printers)

Usage:
  uv run --with manifold3d --with numpy python3 build_lamp.py
"""

import math
import os
import struct
import time

import numpy as np
from manifold3d import Manifold, Mesh

# ---------------------------------------------------------------- parameters
SOURCE_STL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "man statue 3d model.stl")
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stl")

# Scale & leveling (at 2.28x, width X = 177.0 mm fits A1 mini 180 mm bed and
# the sculpted ~16 mm socket becomes ~36.5 mm -> natural 1:1 match for E27 Ø37 mm)
SCALE = 2.28
PITCH_DEG = -2.65        # tilts slightly back so both knees AND feet sit level on Z=0
BOTTOM_TRIM = 1.2        # trims bottom 1.2 mm flat for stable bed adhesion
SIMPLIFY_TOL = 0.03      # mesh simplification tolerance in 1x mm (~300k tris, crisp detail)

# E27 socket parameters (aligned with plastic-lighthouse/softbox.py)
SOCKET_D = 37.0          # measured outer diameter of the E27 socket body
HOLE_CLEAR = 0.2         # sleeve bore = SOCKET_D + HOLE_CLEAR (37.2 mm)
HOLE_D = SOCKET_D + HOLE_CLEAR
SLEEVE_WALL = 2.4        # wall thickness around the socket (OD = 42.0 mm)
SLEEVE_OD = HOLE_D + 2 * SLEEVE_WALL
CHAMFER = 1.2            # lead-in chamfer at front and rear of the E27 bore

# Sculpted lamp axis in original 1x coordinates (before pitch & scale):
# rear cap center -> front bulb tip (25.0 deg elevation; becomes ~27.7 deg after pitch)
ORIG_REAR = (0.0, 9.9, 19.6)
ORIG_TIP = (0.0, -44.7, 45.1)
SOCKET_FRONT_T_1X = 21.5   # axial position (1x mm from rear) where real E27 socket front sits
SLEEVE_REAR_T_1X = -1.5    # rear end of clean sleeve (exits under pelvis between shins)

# A1 mini build volume & split planes (in final scaled mm)
BED_MAX = 180.0
Z_SPLIT = 165.0            # horizontal split at waist
Y_SPLIT = 72.0             # vertical split behind glutes/lower-back, across ankles

# Alignment dowel pins (separate printed pins so all cut faces lie 100% flat on bed)
PIN_CLEAR = 0.25           # radial/diametral gap: hole_d = pin_d + 2*PIN_CLEAR? No, diametral +0.4mm
WAIST_PIN_D = 8.0
WAIST_HOLE_D = 8.4
WAIST_PIN_HALF_L = 9.5
WAIST_PIN_XY = [(-30.0, 18.0), (30.0, 18.0)]

ANKLE_PIN_D = 6.0
ANKLE_HOLE_D = 6.4
ANKLE_PIN_HALF_L = 9.0
# Ankle pin centers at Y=Y_SPLIT (computed dynamically from cross-section, or set cleanly)
ANKLE_PIN_XZ = [(-26.0, 18.0), (26.0, 18.0)]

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
        fh.write(b"man-lamp-e27".ljust(80, b" "))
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
        f"  {name:24s} {sx:6.1f} x {sy:6.1f} x {sz:6.1f} mm | "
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
    """Level, scale, remove sculpted lamp, and integrate clean E27 Ø37.2 mm sleeve."""
    leveled_1x = base_1x.rotate([PITCH_DEG, 0.0, 0.0])
    z0_1x = leveled_1x.bounding_box()[2]

    # Scale and trim bottom flat at Z = 0
    statue = leveled_1x.translate([0.0, 0.0, -z0_1x]).scale([SCALE, SCALE, SCALE])
    statue = statue.translate([0.0, 0.0, -BOTTOM_TRIM])
    bb = statue.bounding_box()
    bed_cut = Manifold.cube([500.0, 500.0, 50.0]).translate([-250.0, -250.0, -50.0])
    statue = statue - bed_cut

    # Transform original lamp axis into leveled+scaled coordinates
    p_rear = xform_1x_point(ORIG_REAR, PITCH_DEG, z0_1x, SCALE, BOTTOM_TRIM)
    p_tip = xform_1x_point(ORIG_TIP, PITCH_DEG, z0_1x, SCALE, BOTTOM_TRIM)
    dy = p_tip[1] - p_rear[1]
    dz = p_tip[2] - p_rear[2]
    elev_deg = math.degrees(math.atan2(dz, -dy))
    rot_x = 90.0 - elev_deg  # maps +Z to forward-up lamp axis (0, -cos(e), sin(e))

    def on_axis(obj: Manifold) -> Manifold:
        return obj.rotate([rot_x, 0.0, 0.0]).translate(list(p_rear))

    t_front = SOCKET_FRONT_T_1X * SCALE
    t_rear = SLEEVE_REAR_T_1X * SCALE
    sleeve_len = t_front - t_rear
    print(
        f"Lamp axis: elev={elev_deg:.2f} deg | sleeve len={sleeve_len:.1f} mm | "
        f"bore=Ø{HOLE_D:.1f} mm | sleeve OD=Ø{SLEEVE_OD:.1f} mm"
    )

    # 1) Remove the old sculpted bulb in front of t_front:
    #    Use a cone starting cleanly at sleeve radius (SLEEVE_OD/2) at t_front and widening
    #    forward so it erases 100% of the sculpted bulb without scooping into the pelvis above.
    bulb_r_front = SLEEVE_OD / 2.0 + 0.3
    bulb_r_wide = 12.8 * SCALE
    bulb_eraser = (
        Manifold.cylinder(18.0, bulb_r_front, bulb_r_wide, SEG).translate([0.0, 0.0, t_front - 0.5])
        + Manifold.cylinder(48.0 * SCALE, bulb_r_wide, bulb_r_wide, SEG).translate(
            [0.0, 0.0, t_front + 17.0]
        )
    )
    # Remove only the underside sculpted ribbed socket remnants (local +Y after rot_x points
    # slightly DOWN-BACK; let's check: rotX(+62.3) maps (0,1,0) -> (0, cos 62.3, sin 62.3) = UP-BACK!
    # So local -Y points DOWN-FRONT toward the floor/underneath!).
    rib_eraser = (
        Manifold.cylinder(sleeve_len + 10.0, SLEEVE_OD / 2.0 + 1.0, SLEEVE_OD / 2.0 + 1.0, SEG)
        .translate([0.0, -4.5, t_rear - 5.0])
    )

    cleaned = statue - on_axis(bulb_eraser) - on_axis(rib_eraser)

    # 2) Add a clean, rigid cylindrical sleeve (OD = 42.0 mm, wall = 2.4 mm) for the E27 socket
    sleeve = Manifold.cylinder(sleeve_len, SLEEVE_OD / 2.0, SLEEVE_OD / 2.0, SEG).translate(
        [0.0, 0.0, t_rear]
    )
    body = cleaned + on_axis(sleeve)

    # 3) Subtract the E27 socket through-bore (Ø37.2 mm) + lead-in chamfers on both ends
    bore = Manifold.cylinder(sleeve_len + 60.0, HOLE_D / 2.0, HOLE_D / 2.0, SEG).translate(
        [0.0, 0.0, t_rear - 30.0]
    )
    front_chamfer = Manifold.cylinder(
        CHAMFER + 0.5, HOLE_D / 2.0, HOLE_D / 2.0 + CHAMFER + 0.5, SEG
    ).translate([0.0, 0.0, t_front - CHAMFER])
    rear_chamfer = Manifold.cylinder(
        CHAMFER + 0.5, HOLE_D / 2.0 + CHAMFER + 0.5, HOLE_D / 2.0, SEG
    ).translate([0.0, 0.0, t_rear - 0.5])

    body = body - on_axis(bore) - on_axis(front_chamfer) - on_axis(rear_chamfer)
    # Re-trim bed in case rear chamfer/sleeve touched anything (it won't, Z > 15mm, safety check)
    body = body - bed_cut

    # Keep only the main connected component (drops any stray micro-slivers)
    comps = body.decompose()
    if len(comps) > 1:
        vols = sorted([c.volume() / 1000.0 for c in comps], reverse=True)
        print(f"  Dropped {len(comps)-1} tiny detached sliver(s): {[round(v, 4) for v in vols[1:]]} cm3")
        body = max(comps, key=lambda c: c.volume())

    # Also construct a dummy E27 socket + A60 bulb for visual verification (not exported to stl/)
    dummy_sock = Manifold.cylinder(50.0, SOCKET_D / 2.0, SOCKET_D / 2.0, 96).translate(
        [0.0, 0.0, t_front - 50.0]
    )
    dummy_neck = Manifold.cylinder(45.0, 15.0, 28.0, 96).translate([0.0, 0.0, t_front])
    dummy_globe = Manifold.sphere(30.0, 96).translate([0.0, 0.0, t_front + 62.0])
    dummy_lamp = on_axis(dummy_sock + dummy_neck + dummy_globe)

    return body, dummy_lamp, elev_deg


def split_for_a1_mini(full: Manifold):
    """Split full model into 3+1 A1-mini-printable parts with flat cut faces and dowel holes."""
    big = 600.0
    upper_box = Manifold.cube([big, big, big]).translate([-big / 2, -big / 2, Z_SPLIT])
    lower_box = Manifold.cube([big, big, big]).translate([-big / 2, -big / 2, Z_SPLIT - big])

    front_box = Manifold.cube([big, big, big]).translate([-big / 2, Y_SPLIT - big, -50.0])
    rear_box = Manifold.cube([big, big, big]).translate([-big / 2, Y_SPLIT, -50.0])

    upper = full ^ upper_box
    lower = full ^ lower_box

    lower_main = lower ^ front_box
    feet_both = lower ^ rear_box

    # Compute exact centroids of left and right ankle cut faces at Y = Y_SPLIT for dowel placement
    fv = np.asarray(feet_both.to_mesh().vert_properties)[:, :3]
    cut_pts = fv[np.abs(fv[:, 1] - Y_SPLIT) < 1.5]
    ankle_centers = []
    for side in (-1, 1):
        pts = cut_pts[cut_pts[:, 0] * side > 0]
        cx = float(np.median(pts[:, 0]))
        cz = float(np.median(pts[:, 2]))
        ankle_centers.append((cx, cz))
    print(f"  Ankle dowel centers at Y={Y_SPLIT}: {[(round(x,1), round(z,1)) for x, z in ankle_centers]}")

    # Cut waist dowel holes (vertical along Z, centered at Z_SPLIT)
    for x, y in WAIST_PIN_XY:
        hole = Manifold.cylinder(
            2 * (WAIST_PIN_HALF_L + 1.0), WAIST_HOLE_D / 2.0, WAIST_HOLE_D / 2.0, 64
        ).translate([x, y, Z_SPLIT - (WAIST_PIN_HALF_L + 1.0)])
        upper = upper - hole
        lower_main = lower_main - hole

    # Cut ankle dowel holes (horizontal along Y, centered at Y_SPLIT)
    for x, z in ankle_centers:
        hole = (
            Manifold.cylinder(
                2 * (ANKLE_PIN_HALF_L + 1.0), ANKLE_HOLE_D / 2.0, ANKLE_HOLE_D / 2.0, 64
            )
            .rotate([-90.0, 0.0, 0.0])
            .translate([x, Y_SPLIT - (ANKLE_PIN_HALF_L + 1.0), z])
        )
        lower_main = lower_main - hole
        feet_both = feet_both - hole

    # Separate left and right feet so each prints cleanly flat on its Y_SPLIT cut face
    left_box = Manifold.cube([big, big, big]).translate([-big, -big / 2, -50.0])
    right_box = Manifold.cube([big, big, big]).translate([0.0, -big / 2, -50.0])
    foot_left = feet_both ^ left_box
    foot_right = feet_both ^ right_box

    # Orient each part directly in its optimal flat print orientation on Z = 0:
    # - lower_main: upright (knees on Z=0)
    # - upper: upright (flat Z_SPLIT waist cut on Z=0)
    # - feet: rotate +90 deg around X so the flat Y_SPLIT cut face sits flat on Z=0!
    part1_lower = drop_to_bed(lower_main)
    part2_upper = drop_to_bed(upper)
    part3_foot_l = drop_to_bed(foot_left.rotate([90.0, 0.0, 0.0]))
    part3_foot_r = drop_to_bed(foot_right.rotate([90.0, 0.0, 0.0]))

    # Build printable alignment pins (chamfered ends, laid out nicely on Z=0)
    def pin(d, length):
        c = 0.8
        body = Manifold.cylinder(length - 2 * c, d / 2.0, d / 2.0, 48).translate([0, 0, c])
        bot = Manifold.cylinder(c, d / 2.0 - c, d / 2.0, 48)
        top = Manifold.cylinder(c, d / 2.0, d / 2.0 - c, 48).translate([0, 0, length - c])
        return bot + body + top

    pins = (
        pin(WAIST_PIN_D, 2 * WAIST_PIN_HALF_L - 0.6).translate([-24, 0, 0])
        + pin(WAIST_PIN_D, 2 * WAIST_PIN_HALF_L - 0.6).translate([-8, 0, 0])
        + pin(ANKLE_PIN_D, 2 * ANKLE_PIN_HALF_L - 0.6).translate([8, 0, 0])
        + pin(ANKLE_PIN_D, 2 * ANKLE_PIN_HALF_L - 0.6).translate([22, 0, 0])
    )
    part4_pins = drop_to_bed(pins)

    return part1_lower, part2_upper, part3_foot_l, part3_foot_r, part4_pins


def build_tilted_fit_test(elev_deg: float) -> Manifold:
    """
    Small test strip with 3 E27 socket sleeves tilted at the exact print angle (elev_deg):
      1 notch = HOLE_D - 0.3 (36.9 mm)
      2 notches = HOLE_D     (37.2 mm, nominal from plastic-lighthouse)
      3 notches = HOLE_D + 0.3 (37.5 mm)
    Print this first in PETG to confirm exact friction fit at the tilted print angle!
    """
    pitch = SLEEVE_OD + 8.0
    base_h = 3.0
    sleeve_h = 22.0
    rot_x = 90.0 - elev_deg

    # Build 3 tilted sleeves on a flat base plate (raised to Z=26 so full 360° wall sits above plate)
    z_ctr = 26.0
    base = Manifold.cube([3 * pitch, 52.0, base_h]).translate([-1.5 * pitch, -26.0, 0.0])
    part = base
    for i, dd in enumerate((-0.3, 0.0, 0.3)):
        x = (i - 1) * pitch
        cyl_out = (
            Manifold.cylinder(sleeve_h, SLEEVE_OD / 2.0, SLEEVE_OD / 2.0, 96)
            .translate([0, 0, -sleeve_h / 2.0])
            .rotate([rot_x, 0, 0])
            .translate([x, 0.0, z_ctr])
        )
        # Cradle support block under sleeve down to bed so it prints cleanly without floating
        cradle = Manifold.cube([SLEEVE_OD, 36.0, z_ctr]).translate([x - SLEEVE_OD / 2.0, -18.0, 0.0])
        part = part + cyl_out + cradle

    # Cut the 3 tilted bores + notches
    for i, dd in enumerate((-0.3, 0.0, 0.3)):
        x = (i - 1) * pitch
        d = HOLE_D + dd
        bore = (
            Manifold.cylinder(sleeve_h + 50.0, d / 2.0, d / 2.0, 96)
            .translate([0, 0, -(sleeve_h + 50.0) / 2.0])
            .rotate([rot_x, 0, 0])
            .translate([x, 0.0, z_ctr])
        )
        part = part - bore
        # Notches along front edge of base plate: 1 = tight, 2 = nominal, 3 = loose
        for k in range(i + 1):
            notch = Manifold.cube([2.0, 5.0, base_h + 2.0]).translate([x - 5.0 + k * 4.0, -26.5, -1.0])
            part = part - notch

    # Trim anything protruding below Z = 0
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

    print("\nBuilding E27 lamp statue...")
    full, dummy_lamp, elev_deg = build_full_lamp(base)

    print("\nSplitting for Bambu Lab A1 mini (180 x 180 x 180 mm)...")
    p1, p2, p3l, p3r, p4 = split_for_a1_mini(full)
    fit = build_tilted_fit_test(elev_deg)

    print("\nExporting STLs to stl/:")
    report_and_save("fit_test.stl", fit, check_bed=True)
    report_and_save("part1_lower_main.stl", p1, check_bed=True)
    report_and_save("part2_upper_torso.stl", p2, check_bed=True)
    report_and_save("part3_foot_left.stl", p3l, check_bed=True)
    report_and_save("part3_foot_right.stl", p3r, check_bed=True)
    report_and_save("part4_pins.stl", p4, check_bed=True)
    report_and_save("full_assembled.stl", drop_to_bed(full), check_bed=False)

    # Save dummy lamp into scratch if requested via env var (for visual fit rendering)
    dummy_out = os.environ.get("DUMMY_LAMP_OUT")
    if dummy_out:
        bb = full.bounding_box()
        cx = 0.5 * (bb[0] + bb[3])
        cy = 0.5 * (bb[1] + bb[4])
        write_stl(dummy_lamp.translate([-cx, -cy, -bb[2]]), dummy_out)

    print(f"\nDone in {time.time() - t0:.1f}s. All A1 mini parts verified <= {BED_MAX:.0f} mm.")


if __name__ == "__main__":
    main()
