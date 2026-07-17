"""
Generate desk-lamp v0.1 integrated prototype STL.

Validates in one print:
  - Living hinge thickness (three variants: 0.6 / 0.7 / 0.8mm)
  - Base stability at full arm extension
  - Arm position-holding (drift test)
  - Folded height

Geometry (all dimensions in mm, from design.md):
  Base unit: 8mm
  Arm cross-section: 8mm square
  Arm length: 100mm (two segments, hinged at midpoint)
  Shade shell: 70mm diameter, 40mm deep (no LED holder — shell only)
  Base: 80x80mm, 20mm tall, solid infill

Hinge variants: three side-by-side on same arm, labeled by recess depth.
  The arm is 24mm wide total (3 × 8mm), each 8mm lane has a different hinge thickness.

Print settings: PETG, 0.2mm layer, 100% infill base, 3 perimeters arm/shade.
Layer orientation: arm lies flat on bed — hinge flex axis perpendicular to layers.
"""

import struct, math, os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "prints")
os.makedirs(OUTPUT_DIR, exist_ok=True)

HINGE_THICKNESSES = [0.6, 0.7, 0.8]

BASE_W = 80.0
BASE_D = 80.0
BASE_H = 20.0

ARM_W = 8.0          # single lane width
ARM_TOTAL_W = 24.0   # 3 lanes
ARM_H = 8.0          # arm height (cross-section)
ARM_SEG = 100.0      # length of each arm segment
HINGE_ZONE = 5.0     # hinge width
RAMP = 1.0

SHADE_D = 70.0       # diameter
SHADE_DEPTH = 40.0
SHADE_WALL = 2.5


# ── low-level STL helpers ──────────────────────────────────────────────────

def write_stl(triangles, filepath):
    with open(filepath, "wb") as f:
        f.write(b"\x00" * 80)
        f.write(struct.pack("<I", len(triangles)))
        for n, v0, v1, v2 in triangles:
            f.write(struct.pack("<3f", *n))
            f.write(struct.pack("<3f", *v0))
            f.write(struct.pack("<3f", *v1))
            f.write(struct.pack("<3f", *v2))
            f.write(struct.pack("<H", 0))


def quad(v0, v1, v2, v3, n):
    return [(n, v0, v1, v2), (n, v0, v2, v3)]


def box(x0, y0, z0, x1, y1, z1):
    """Solid box as 12 triangles."""
    tris = []
    tris += quad((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0), (0,0,-1))
    tris += quad((x0,y0,z1),(x0,y1,z1),(x1,y1,z1),(x1,y0,z1), (0,0, 1))
    tris += quad((x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1), (-1,0,0))
    tris += quad((x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0), ( 1,0,0))
    tris += quad((x0,y0,z0),(x0,y0,z1),(x1,y0,z1),(x1,y0,z0), (0,-1,0))
    tris += quad((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1), (0, 1,0))
    return tris


def cylinder_z(cx, cy, z0, z1, r, n=24):
    """Hollow cylinder (tube) along Z. Outer surface only — use for shade."""
    tris = []
    for i in range(n):
        a0 = 2*math.pi * i / n
        a1 = 2*math.pi * (i+1) / n
        x0_, y0_ = cx + r*math.cos(a0), cy + r*math.sin(a0)
        x1_, y1_ = cx + r*math.cos(a1), cy + r*math.sin(a1)
        nx0, ny0 = math.cos(a0), math.sin(a0)
        # side quad
        tris += quad((x0_,y0_,z0),(x1_,y1_,z0),(x1_,y1_,z1),(x0_,y0_,z1),
                     ((nx0+math.cos(a1))/2, (ny0+math.sin(a1))/2, 0))
        # bottom ring
        tris.append(((0,0,-1),(cx,cy,z0),(x1_,y1_,z0),(x0_,y0_,z0)))
        # top ring
        tris.append(((0,0, 1),(cx,cy,z1),(x0_,y0_,z1),(x1_,y1_,z1)))
    return tris


# ── compound geometry ──────────────────────────────────────────────────────

def build_arm_with_hinges(y_offset=0.0):
    """
    Two-segment arm (total 200mm) with three hinge lanes side by side.
    Lies flat on bed (arm runs along X, height along Z).
    Hinge at X = ARM_SEG (midpoint between segments).
    y_offset: Y position of the arm on the bed.
    """
    tris = []
    total_len = ARM_SEG * 2
    hinge_x = ARM_SEG

    for lane, ht in enumerate(HINGE_THICKNESSES):
        y0 = y_offset + lane * ARM_W
        y1 = y0 + ARM_W

        # Key X positions
        x_hs = hinge_x - HINGE_ZONE/2 - RAMP
        x_h0 = hinge_x - HINGE_ZONE/2
        x_h1 = hinge_x + HINGE_ZONE/2
        x_he = hinge_x + HINGE_ZONE/2 + RAMP

        zb_f = 0.0;       zt_f = ARM_H           # full thickness
        zb_h = (ARM_H - ht)/2; zt_h = (ARM_H + ht)/2  # hinge thinned

        profile = [
            (0,          zb_f, zt_f),
            (x_hs,       zb_f, zt_f),
            (x_h0,       zb_h, zt_h),
            (x_h1,       zb_h, zt_h),
            (x_he,       zb_f, zt_f),
            (total_len,  zb_f, zt_f),
        ]

        for i in range(len(profile)-1):
            xa, zba, zta = profile[i]
            xb, zbb, ztb = profile[i+1]
            tris += quad((xa,y0,zba),(xb,y0,zbb),(xb,y0,ztb),(xa,y0,zta),(0,-1,0))
            tris += quad((xa,y1,zba),(xa,y1,zta),(xb,y1,ztb),(xb,y1,zbb),(0, 1,0))
            tris += quad((xa,y0,zba),(xa,y1,zba),(xb,y1,zbb),(xb,y0,zbb),(0,0,-1))
            tris += quad((xa,y0,zta),(xb,y0,ztb),(xb,y1,ztb),(xa,y1,zta),(0,0, 1))

        # end caps
        xa,zba,zta = profile[0]
        tris += quad((xa,y0,zba),(xa,y0,zta),(xa,y1,zta),(xa,y1,zba),(-1,0,0))
        xa,zba,zta = profile[-1]
        tris += quad((xa,y0,zba),(xa,y1,zba),(xa,y1,zta),(xa,y0,zta),( 1,0,0))

    return tris


def build_base(x_offset=0.0, y_offset=0.0):
    return box(x_offset, y_offset, 0,
               x_offset + BASE_W, y_offset + BASE_D, BASE_H)


def build_shade_shell(cx, cy, z0):
    """Thin-wall cylinder for shade — outer wall only."""
    r_out = SHADE_D / 2
    r_in  = r_out - SHADE_WALL
    tris = []
    n = 32
    z1 = z0 + SHADE_DEPTH
    for i in range(n):
        a0 = 2*math.pi*i/n
        a1 = 2*math.pi*(i+1)/n
        xo0,yo0 = cx+r_out*math.cos(a0), cy+r_out*math.sin(a0)
        xo1,yo1 = cx+r_out*math.cos(a1), cy+r_out*math.sin(a1)
        xi0,yi0 = cx+r_in*math.cos(a0),  cy+r_in*math.sin(a0)
        xi1,yi1 = cx+r_in*math.cos(a1),  cy+r_in*math.sin(a1)
        nm = (math.cos((a0+a1)/2), math.sin((a0+a1)/2), 0)
        # outer wall
        tris += quad((xo0,yo0,z0),(xo1,yo1,z0),(xo1,yo1,z1),(xo0,yo0,z1), nm)
        # inner wall
        ni = (-nm[0],-nm[1],0)
        tris += quad((xi0,yi0,z0),(xi0,yi0,z1),(xi1,yi1,z1),(xi1,yi1,z0), ni)
        # bottom annulus
        tris += [(( 0, 0,-1),(cx,cy,z0),(xo1,yo1,z0),(xo0,yo0,z0)),
                 (( 0, 0,-1),(cx,cy,z0),(xi0,yi0,z0),(xi1,yi1,z0))]
        # top annulus
        tris += [(( 0, 0, 1),(cx,cy,z1),(xo0,yo0,z1),(xo1,yo1,z1)),
                 (( 0, 0, 1),(cx,cy,z1),(xi1,yi1,z1),(xi0,yi0,z1))]
    return tris


# ── assemble and write ─────────────────────────────────────────────────────

all_tris = []

# Base — centered at origin in X, starts at Y=0
bx = (ARM_TOTAL_W - BASE_W) / 2   # center base under arm
all_tris += build_base(x_offset=bx, y_offset=0)

# Arm — lies flat, Y=0..24, X=0..200, Z=0..8
# Positioned so midpoint (hinge) is over base center
arm_x = -(ARM_SEG - BASE_W/2 + bx)  # shift so segment 1 end aligns with base center
all_tris += build_arm_with_hinges(y_offset=BASE_D + 10)  # separate from base on bed

# Shade shell — placed next to arm on bed for separate inspection
shade_cx = ARM_TOTAL_W / 2
shade_cy = BASE_D + ARM_H + 20 + SHADE_D/2 + 10
all_tris += build_shade_shell(cx=shade_cx, cy=shade_cy, z0=0)

path = os.path.join(OUTPUT_DIR, "desk_lamp_prototype_v01.stl")
write_stl(all_tris, path)
print(f"Written: {path}  ({len(all_tris)} triangles)")
print()
print("Parts in this file:")
print("  Base:        80x80x20mm solid block")
print("  Arm:         3-lane hinge arm (0.6/0.7/0.8mm), total 200mm long")
print("  Shade shell: 70mm diameter, 40mm deep, 2.5mm wall")
print()
print("What to validate:")
print("  1. Hinge — fold each lane 10x, record smooth/stiff/fractured")
print("  2. Base — stand arm upright on base, check tip resistance")
print("  3. Arm drift — hold arm at 90deg, release, check if it holds")
print("  4. Folded height — fold arm flat, measure total height")
print()
print("Print settings: PETG, 0.2mm layer, 100% infill (base), 3 perimeters (arm/shade)")
print("Lay arm flat on bed — hinge flex axis must be perpendicular to layer lines")
