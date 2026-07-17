"""
Generate living hinge test strips for desk-lamp DP-01.

Outputs three STL files:
  hinge_test_0.6mm.stl
  hinge_test_0.7mm.stl
  hinge_test_0.8mm.stl

Each strip: 80mm long x 20mm wide x 2.5mm thick
Hinge zone: 5mm wide, centered at 40mm, thinned to target thickness.

Print all three in one bed session. Lay flat, hinge axis perpendicular to layer lines.
"""

import struct
import numpy as np
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "prints")
os.makedirs(OUTPUT_DIR, exist_ok=True)

STRIP_LENGTH = 80.0   # mm, X axis
STRIP_WIDTH  = 20.0   # mm, Y axis
STRIP_THICK  = 2.5    # mm, Z axis — full thickness
HINGE_WIDTH  = 5.0    # mm, centered at X=40
HINGE_CENTER = 40.0   # mm from X=0


def write_stl(triangles, filepath):
    """Write binary STL from list of (normal, v0, v1, v2) tuples."""
    with open(filepath, "wb") as f:
        f.write(b"\x00" * 80)  # header
        f.write(struct.pack("<I", len(triangles)))
        for normal, v0, v1, v2 in triangles:
            f.write(struct.pack("<3f", *normal))
            f.write(struct.pack("<3f", *v0))
            f.write(struct.pack("<3f", *v1))
            f.write(struct.pack("<3f", *v2))
            f.write(struct.pack("<H", 0))  # attribute


def quad(v0, v1, v2, v3, normal):
    """Two triangles from a quad (v0,v1,v2,v3 in order)."""
    return [
        (normal, v0, v1, v2),
        (normal, v0, v2, v3),
    ]


def build_hinge_strip(hinge_thickness):
    """
    Build a strip with a thinned hinge zone.

    Cross-section (side view, X-Z plane):
      Full thickness (2.5mm) on both sides of hinge zone.
      Hinge zone (5mm wide): thinned symmetrically top and bottom.
      Taper transition: 1mm ramp on each side of hinge zone.
    """
    tris = []
    W = STRIP_WIDTH
    T = STRIP_THICK
    HT = hinge_thickness
    HC = HINGE_CENTER
    HW = HINGE_WIDTH
    RAMP = 1.0  # mm taper on each side

    # X positions of profile key points
    x0 = 0.0
    x1 = HC - HW / 2 - RAMP   # start of taper down
    x2 = HC - HW / 2           # hinge zone start (full thin)
    x3 = HC + HW / 2           # hinge zone end
    x4 = HC + HW / 2 + RAMP   # end of taper up
    x5 = STRIP_LENGTH

    # Z profile: (x, z_bottom, z_top)
    # Symmetric thinning — top surface dips down, bottom surface rises up
    z_bot_full = 0.0
    z_top_full = T
    z_bot_hinge = (T - HT) / 2
    z_top_hinge = (T + HT) / 2

    profile = [
        (x0, z_bot_full,  z_top_full),
        (x1, z_bot_full,  z_top_full),
        (x2, z_bot_hinge, z_top_hinge),
        (x3, z_bot_hinge, z_top_hinge),
        (x4, z_bot_full,  z_top_full),
        (x5, z_bot_full,  z_top_full),
    ]

    # Build faces along Y=0 (front) and Y=W (back), then caps and top/bottom
    for i in range(len(profile) - 1):
        xa, zb_a, zt_a = profile[i]
        xb, zb_b, zt_b = profile[i + 1]

        # Front face (Y=0, normal 0,-1,0)
        tris += quad(
            (xa, 0, zb_a), (xb, 0, zb_b),
            (xb, 0, zt_b), (xa, 0, zt_a),
            (0, -1, 0)
        )
        # Back face (Y=W, normal 0,+1,0)
        tris += quad(
            (xa, W, zb_a), (xa, W, zt_a),
            (xb, W, zt_b), (xb, W, zb_b),
            (0, 1, 0)
        )
        # Bottom face (normal 0,0,-1)
        tris += quad(
            (xa, 0, zb_a), (xa, W, zb_a),
            (xb, W, zb_b), (xb, 0, zb_b),
            (0, 0, -1)
        )
        # Top face (normal 0,0,+1)
        tris += quad(
            (xa, 0, zt_a), (xb, 0, zt_b),
            (xb, W, zt_b), (xa, W, zt_a),
            (0, 0, 1)
        )

    # Left cap (X=0, normal -1,0,0)
    xa, zb, zt = profile[0]
    tris += quad(
        (xa, 0, zb), (xa, 0, zt),
        (xa, W, zt), (xa, W, zb),
        (-1, 0, 0)
    )
    # Right cap (X=L, normal +1,0,0)
    xa, zb, zt = profile[-1]
    tris += quad(
        (xa, 0, zb), (xa, W, zb),
        (xa, W, zt), (xa, 0, zt),
        (1, 0, 0)
    )

    return tris


for thickness in [0.6, 0.7, 0.8]:
    tris = build_hinge_strip(thickness)
    name = f"hinge_test_{thickness:.1f}mm.stl"
    path = os.path.join(OUTPUT_DIR, name)
    write_stl(tris, path)
    print(f"Written: {path}  ({len(tris)} triangles)")

print("\nDone. Send all three STL files to Bambu Lab.")
print("Print settings: PETG, 0.2mm layer, 100% infill, lay flat on bed.")
