"""
Generate joint tolerance test piece for desk-lamp DP-01.

Two STL files:
  tolerance_test_pin.stl   — single pin, 8mm diameter, 15mm long
  tolerance_test_sockets.stl — three sockets at 0.1 / 0.2 / 0.3mm radial clearance

Test protocol:
  1. Print both files in PETG, 0.2mm layer, 3 perimeters, 100% infill
  2. Try each socket on the pin
  3. Target: tightest fit that rotates smoothly by hand with moderate force
  4. Record result in design.md Evidence (EVD-02) and shared/manufacturing/fdm-mechanisms.md
"""

import struct, math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "prints")
os.makedirs(OUT, exist_ok=True)

PIN_D   = 8.0    # mm — nominal pin diameter
PIN_L   = 15.0   # mm — pin length
BASE_W  = 20.0
BASE_D  = 20.0
BASE_H  = 5.0

SOCKET_CLEARANCES = [0.1, 0.2, 0.3]   # radial clearance in mm
SOCKET_DEPTH      = 12.0               # mm — socket depth
SOCKET_BLOCK_W    = 20.0
SOCKET_BLOCK_D    = 20.0
SOCKET_BLOCK_H    = 10.0
SOCKET_SPACING    = 5.0                # gap between socket blocks

N_CIRCLE = 32   # polygon approximation for circles


# ── helpers ────────────────────────────────────────────────────────────────

def write_stl(tris, path):
    with open(path, "wb") as f:
        f.write(b"\x00" * 80)
        f.write(struct.pack("<I", len(tris)))
        for n, v0, v1, v2 in tris:
            f.write(struct.pack("<3f", *n))
            f.write(struct.pack("<3f", *v0))
            f.write(struct.pack("<3f", *v1))
            f.write(struct.pack("<3f", *v2))
            f.write(struct.pack("<H", 0))


def quad(v0, v1, v2, v3, n):
    return [(n, v0, v1, v2), (n, v0, v2, v3)]


def box(x0, y0, z0, x1, y1, z1):
    tris = []
    tris += quad((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0), (0, 0,-1))
    tris += quad((x0,y0,z1),(x0,y1,z1),(x1,y1,z1),(x1,y0,z1), (0, 0, 1))
    tris += quad((x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1), (-1,0, 0))
    tris += quad((x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0), ( 1,0, 0))
    tris += quad((x0,y0,z0),(x0,y0,z1),(x1,y0,z1),(x1,y0,z0), (0,-1, 0))
    tris += quad((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1), (0, 1, 0))
    return tris


def cylinder(cx, cy, z0, z1, r, n=N_CIRCLE, outward=True):
    """Solid cylinder along Z axis."""
    tris = []
    sign = 1 if outward else -1
    for i in range(n):
        a0 = 2*math.pi*i/n
        a1 = 2*math.pi*(i+1)/n
        x0, y0 = cx + r*math.cos(a0), cy + r*math.sin(a0)
        x1, y1 = cx + r*math.cos(a1), cy + r*math.sin(a1)
        nm = (sign*(math.cos(a0)+math.cos(a1))/2,
              sign*(math.sin(a0)+math.sin(a1))/2, 0)
        # side
        if outward:
            tris += quad((x0,y0,z0),(x1,y1,z0),(x1,y1,z1),(x0,y0,z1), nm)
        else:
            tris += quad((x0,y0,z0),(x0,y0,z1),(x1,y1,z1),(x1,y1,z0), nm)
        # bottom cap
        tris.append(((0,0,-1),(cx,cy,z0),(x1,y1,z0),(x0,y0,z0)) if outward
                    else ((0,0,-1),(cx,cy,z0),(x0,y0,z0),(x1,y1,z0)))
        # top cap
        tris.append(((0,0, 1),(cx,cy,z1),(x0,y0,z1),(x1,y1,z1)) if outward
                    else ((0,0, 1),(cx,cy,z1),(x1,y1,z1),(x0,y0,z1)))
    return tris


def box_with_hole(x0, y0, z0, x1, y1, z1, hx, hy, hr, hole_depth, n=N_CIRCLE):
    """Box with a cylindrical hole from the top face downward."""
    tris = box(x0, y0, z0, x1, y1, z1)

    hz0 = z1 - hole_depth
    hz1 = z1

    # Remove top cap of box — replace with annular top face
    tris = [t for t in tris if not (t[0] == (0,0,1)
            and abs(t[1][2]-z1)<0.001
            and abs(t[2][2]-z1)<0.001
            and abs(t[3][2]-z1)<0.001)]

    # Annular top face (box top minus hole)
    for i in range(n):
        a0 = 2*math.pi*i/n
        a1 = 2*math.pi*(i+1)/n
        ox0, oy0 = hx+hr*math.cos(a0), hy+hr*math.sin(a0)
        ox1, oy1 = hx+hr*math.cos(a1), hy+hr*math.sin(a1)
        # two triangles forming annulus wedge (approximate with box corners not needed)
        tris.append(((0,0,1),(hx,hy,z1),(ox1,oy1,z1),(ox0,oy0,z1)))

    # Hole inner wall
    tris += cylinder(hx, hy, hz0, hz1, hr, n=n, outward=False)

    # Hole bottom
    for i in range(n):
        a0 = 2*math.pi*i/n
        a1 = 2*math.pi*(i+1)/n
        ox0, oy0 = hx+hr*math.cos(a0), hy+hr*math.sin(a0)
        ox1, oy1 = hx+hr*math.cos(a1), hy+hr*math.sin(a1)
        tris.append(((0,0,-1),(hx,hy,hz0),(ox0,oy0,hz0),(ox1,oy1,hz0)))

    return tris


# ── pin part ───────────────────────────────────────────────────────────────

pin_tris = []
# base block
pin_tris += box(0, 0, 0, BASE_W, BASE_D, BASE_H)
# pin cylinder on top center
cx = BASE_W / 2
cy = BASE_D / 2
pin_tris += cylinder(cx, cy, BASE_H, BASE_H + PIN_L, PIN_D/2)

write_stl(pin_tris, os.path.join(OUT, "tolerance_test_pin.stl"))
print(f"Written: tolerance_test_pin.stl  (pin diameter: {PIN_D}mm)")


# ── socket part ────────────────────────────────────────────────────────────

socket_tris = []
for i, clearance in enumerate(SOCKET_CLEARANCES):
    socket_r = PIN_D/2 + clearance
    x0 = i * (SOCKET_BLOCK_W + SOCKET_SPACING)
    x1 = x0 + SOCKET_BLOCK_W
    cx = x0 + SOCKET_BLOCK_W/2
    cy = SOCKET_BLOCK_D/2
    socket_tris += box_with_hole(
        x0, 0, 0, x1, SOCKET_BLOCK_D, SOCKET_BLOCK_H,
        cx, cy, socket_r, SOCKET_DEPTH
    )

write_stl(socket_tris, os.path.join(OUT, "tolerance_test_sockets.stl"))
print(f"Written: tolerance_test_sockets.stl")
print(f"  Socket A: {SOCKET_CLEARANCES[0]}mm clearance (socket diameter {PIN_D + SOCKET_CLEARANCES[0]*2:.1f}mm)")
print(f"  Socket B: {SOCKET_CLEARANCES[1]}mm clearance (socket diameter {PIN_D + SOCKET_CLEARANCES[1]*2:.1f}mm)")
print(f"  Socket C: {SOCKET_CLEARANCES[2]}mm clearance (socket diameter {PIN_D + SOCKET_CLEARANCES[2]*2:.1f}mm)")
print()
print("Print both files: PETG, 0.2mm layer, 3 perimeters, 100% infill")
print("Test: try each socket on the pin. Target = tightest fit that rotates smoothly by hand.")
print("Record result in design.md EVD-02 and shared/manufacturing/fdm-mechanisms.md")
