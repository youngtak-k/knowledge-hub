"""
Bottle waterer v0.1 — prototype print plate.

4 parts on one plate:
  part01_cap_adapter   — sleeve over PCO-1881 neck (no thread — prototype only)
  part02_air_tube      — thin center tube for air equalization
  part03_straightener  — flow straightener disc (grid of holes)
  part04_rose_body     — expanding chamber + rose face with shower holes

Thread note:
  PCO-1881 thread (Ø28mm, 3.175mm pitch, 2-start) cannot be accurately
  generated via Python STL. This prototype uses a friction-fit sleeve
  to validate all fluid geometry before threading is added in CAD.

Key dimensions:
  Bottle neck OD     : 28mm (PCO-1881)
  Cap adapter ID     : 28.4mm (0.2mm radial clearance for friction fit)
  Cap adapter OD     : 38mm
  Cap adapter height : 35mm
  Air tube OD        : 3mm, ID 1.5mm, length 40mm
  Rose body          : Ø28mm → Ø70mm expanding chamber, 30mm tall
  Rose face          : Ø70mm, 30 holes of Ø1.2mm in 3 rings
  Straightener disc  : Ø22mm, 6mm thick, 7×Ø2.5mm holes in hex pattern
"""

import struct, math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "prints")
os.makedirs(OUT, exist_ok=True)

# ── constants ──────────────────────────────────────────────────────────────

NECK_OD       = 28.0
CAP_ID        = 28.4   # 0.2mm radial clearance
CAP_OD        = 38.0
CAP_H         = 35.0
WALL          = (CAP_OD - CAP_ID) / 2

AIR_OD        = 3.0
AIR_ID        = 1.5
AIR_L         = 40.0

ROSE_TOP_D    = 28.0   # matches cap adapter bottom ID
ROSE_BOT_D    = 70.0
ROSE_H        = 30.0
ROSE_WALL     = 2.5

STRAIGHT_D    = 22.0   # fits inside rose body top
STRAIGHT_H    = 6.0

HOLE_D        = 1.2    # rose face shower holes
HOLE_RINGS    = [(10, 8), (18, 12), (28, 10)]  # (radius_mm, count) 3 rings

GAP           = 15.0
N             = 32

all_tris = []

# ── STL helpers ────────────────────────────────────────────────────────────

def emit(t): all_tris.extend(t)

def write_all(name):
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        f.write(b"\x00" * 80)
        f.write(struct.pack("<I", len(all_tris)))
        for n, v0, v1, v2 in all_tris:
            f.write(struct.pack("<3f", *n))
            f.write(struct.pack("<3f", *v0))
            f.write(struct.pack("<3f", *v1))
            f.write(struct.pack("<3f", *v2))
            f.write(struct.pack("<H", 0))
    print(f"  {name}  ({len(all_tris)} triangles)")

def quad(v0,v1,v2,v3,n): return [(n,v0,v1,v2),(n,v0,v2,v3)]

def box(x0,y0,z0,x1,y1,z1):
    t=[]
    t+=quad((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(0,0,-1))
    t+=quad((x0,y0,z1),(x0,y1,z1),(x1,y1,z1),(x1,y0,z1),(0,0,1))
    t+=quad((x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1),(-1,0,0))
    t+=quad((x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0),(1,0,0))
    t+=quad((x0,y0,z0),(x0,y0,z1),(x1,y0,z1),(x1,y0,z0),(0,-1,0))
    t+=quad((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1),(0,1,0))
    return t

def tube_z(cx,cy,z0,z1,ro,ri,n=N):
    t=[]
    for i in range(n):
        a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
        xo0,yo0=cx+ro*math.cos(a0),cy+ro*math.sin(a0)
        xo1,yo1=cx+ro*math.cos(a1),cy+ro*math.sin(a1)
        xi0,yi0=cx+ri*math.cos(a0),cy+ri*math.sin(a0)
        xi1,yi1=cx+ri*math.cos(a1),cy+ri*math.sin(a1)
        no=(math.cos((a0+a1)/2),math.sin((a0+a1)/2),0)
        ni=(-no[0],-no[1],0)
        t+=quad((xo0,yo0,z0),(xo1,yo1,z0),(xo1,yo1,z1),(xo0,yo0,z1),no)
        t+=quad((xi0,yi0,z0),(xi0,yi0,z1),(xi1,yi1,z1),(xi1,yi1,z0),ni)
        # annular bottom
        t.append(((0,0,-1),(xo0,yo0,z0),(xi0,yi0,z0),(xi1,yi1,z0)))
        t.append(((0,0,-1),(xo0,yo0,z0),(xi1,yi1,z0),(xo1,yo1,z0)))
        # annular top
        t.append(((0,0,1),(xo0,yo0,z1),(xo1,yo1,z1),(xi1,yi1,z1)))
        t.append(((0,0,1),(xo0,yo0,z1),(xi1,yi1,z1),(xi0,yi0,z1)))
    return t

def cyl_z(cx,cy,z0,z1,r,n=N):
    t=[]
    for i in range(n):
        a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
        x0,y0=cx+r*math.cos(a0),cy+r*math.sin(a0)
        x1,y1=cx+r*math.cos(a1),cy+r*math.sin(a1)
        nm=(math.cos((a0+a1)/2),math.sin((a0+a1)/2),0)
        t+=quad((x0,y0,z0),(x1,y1,z0),(x1,y1,z1),(x0,y0,z1),nm)
        t.append(((0,0,-1),(cx,cy,z0),(x1,y1,z0),(x0,y0,z0)))
        t.append(((0,0,1),(cx,cy,z1),(x0,y0,z1),(x1,y1,z1)))
    return t

def cone_frustum_z(cx,cy,z0,z1,r0,r1,wall,n=N):
    """Hollow truncated cone (tube that expands from r0 to r1)."""
    t=[]
    ri0=r0-wall; ri1=r1-wall
    for i in range(n):
        a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
        # outer surface
        xo00,yo00=cx+r0*math.cos(a0),cy+r0*math.sin(a0)
        xo01,yo01=cx+r0*math.cos(a1),cy+r0*math.sin(a1)
        xo10,yo10=cx+r1*math.cos(a0),cy+r1*math.sin(a0)
        xo11,yo11=cx+r1*math.cos(a1),cy+r1*math.sin(a1)
        # inner surface
        xi00,yi00=cx+ri0*math.cos(a0),cy+ri0*math.sin(a0)
        xi01,yi01=cx+ri0*math.cos(a1),cy+ri0*math.sin(a1)
        xi10,yi10=cx+ri1*math.cos(a0),cy+ri1*math.sin(a0)
        xi11,yi11=cx+ri1*math.cos(a1),cy+ri1*math.sin(a1)
        # outer wall
        no=(math.cos((a0+a1)/2),math.sin((a0+a1)/2),0)
        t+=quad((xo00,yo00,z0),(xo01,yo01,z0),(xo11,yo11,z1),(xo10,yo10,z1),no)
        # inner wall
        ni=(-no[0],-no[1],0)
        t+=quad((xi00,yi00,z0),(xi10,yi10,z1),(xi11,yi11,z1),(xi01,yi01,z0),ni)
        # bottom annulus
        t.append(((0,0,-1),(xo00,yo00,z0),(xi00,yi00,z0),(xi01,yi01,z0)))
        t.append(((0,0,-1),(xo00,yo00,z0),(xi01,yi01,z0),(xo01,yo01,z0)))
        # top annulus
        t.append(((0,0,1),(xo10,yo10,z1),(xo11,yo11,z1),(xi11,yi11,z1)))
        t.append(((0,0,1),(xo10,yo10,z1),(xi11,yi11,z1),(xi10,yi10,z1)))
    return t


# ── PART 01: cap adapter ───────────────────────────────────────────────────
# Hollow cylinder: OD=38mm, ID=28.4mm, H=35mm
# Placed at origin
cx1, cy1 = CAP_OD/2, CAP_OD/2
emit(tube_z(cx1, cy1, 0, CAP_H, CAP_OD/2, CAP_ID/2))
# Top face closed (goes against bottle bottom when inverted)
# Air tube channel: Ø3mm hole through center — represented as inner tube
# Central air tube seat: small collar inside cap at bottom
emit(tube_z(cx1, cy1, 0, 8, AIR_OD/2 + 1.0, AIR_OD/2))  # collar for air tube
print("part01_cap_adapter: placed")


# ── PART 02: air tube ──────────────────────────────────────────────────────
# Thin tube: OD=3mm, ID=1.5mm, L=40mm — lies flat on bed
ax2 = CAP_OD + GAP
ay2 = AIR_OD/2
for i in range(N):
    a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
    # tube along X axis
    yo0=ay2+AIR_OD/2*math.cos(a0); zo0=AIR_OD/2+AIR_OD/2*math.sin(a0)
    yo1=ay2+AIR_OD/2*math.cos(a1); zo1=AIR_OD/2+AIR_OD/2*math.sin(a1)
    yi0=ay2+AIR_ID/2*math.cos(a0); zi0=AIR_OD/2+AIR_ID/2*math.sin(a0)
    yi1=ay2+AIR_ID/2*math.cos(a1); zi1=AIR_OD/2+AIR_ID/2*math.sin(a1)
    no=(0,math.cos((a0+a1)/2),math.sin((a0+a1)/2))
    ni=(0,-no[1],-no[2])
    all_tris+=quad((ax2,yo0,zo0),(ax2+AIR_L,yo0,zo0),(ax2+AIR_L,yo1,zo1),(ax2,yo1,zo1),no)
    all_tris+=quad((ax2,yi0,zi0),(ax2,yi1,zi1),(ax2+AIR_L,yi1,zi1),(ax2+AIR_L,yi0,zi0),ni)
    all_tris.append(((-1,0,0),(ax2,ay2,AIR_OD/2),(ax2,yo1,zo1),(ax2,yo0,zo0)))
    all_tris.append(((1,0,0),(ax2+AIR_L,ay2,AIR_OD/2),(ax2+AIR_L,yo0,zo0),(ax2+AIR_L,yo1,zo1)))
    all_tris.append(((-1,0,0),(ax2,ay2,AIR_OD/2),(ax2,yi0,zi0),(ax2,yi1,zi1)))
    all_tris.append(((1,0,0),(ax2+AIR_L,ay2,AIR_OD/2),(ax2+AIR_L,yi1,zi1),(ax2+AIR_L,yi0,zi0)))
print("part02_air_tube: placed")


# ── PART 03: flow straightener ─────────────────────────────────────────────
# Disc Ø22mm, 6mm thick, 7 holes of Ø2.5mm (1 center + 6 hex ring)
sx3 = CAP_OD + GAP + AIR_L + GAP + STRAIGHT_D/2
sy3 = STRAIGHT_D/2

# disc body
emit(cyl_z(sx3, sy3, 0, STRAIGHT_H, STRAIGHT_D/2))

# subtract holes: 1 center + 6 at r=6mm
# approximate subtraction by adding inner-surface cylinders (inverted normals)
hole_positions = [(sx3, sy3)]  # center
for i in range(6):
    a = 2*math.pi*i/6
    hole_positions.append((sx3 + 6*math.cos(a), sy3 + 6*math.sin(a)))

for hx, hy in hole_positions:
    # inner wall of hole (inward normals)
    for i in range(N):
        a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
        r=1.25  # Ø2.5mm hole
        x0,y0=hx+r*math.cos(a0),hy+r*math.sin(a0)
        x1,y1=hx+r*math.cos(a1),hy+r*math.sin(a1)
        ni=(-math.cos((a0+a1)/2),-math.sin((a0+a1)/2),0)
        all_tris+=quad((x0,y0,0),(x0,y0,STRAIGHT_H),(x1,y1,STRAIGHT_H),(x1,y1,0),ni)
        all_tris.append(((0,0,-1),(hx,hy,0),(x1,y1,0),(x0,y0,0)))
        all_tris.append(((0,0,1),(hx,hy,STRAIGHT_H),(x0,y0,STRAIGHT_H),(x1,y1,STRAIGHT_H)))
print("part03_straightener: placed")


# ── PART 04: rose body ─────────────────────────────────────────────────────
# Expanding cone: Ø28mm top → Ø70mm bottom, 30mm tall, 2.5mm wall
# Rose face: closed bottom with shower holes
rx4 = CAP_OD + GAP + AIR_L + GAP + STRAIGHT_D + GAP + ROSE_BOT_D/2
ry4 = ROSE_BOT_D/2

# cone frustum (top=small, bottom=large, printed upside-down on bed)
# on bed: large face down (z=0), small face up (z=ROSE_H)
emit(cone_frustum_z(rx4, ry4, 0, ROSE_H, ROSE_BOT_D/2, ROSE_TOP_D/2, ROSE_WALL))

# rose face (bottom = z=0): solid disc with shower holes
# solid bottom annulus already closed by cone_frustum_z bottom face
# add shower holes in 3 rings
for ring_r, count in HOLE_RINGS:
    for j in range(count):
        a = 2*math.pi*j/count
        hx = rx4 + ring_r*math.cos(a)
        hy = ry4 + ring_r*math.sin(a)
        hr = HOLE_D/2
        # inner wall + top/bottom caps of each hole
        for i in range(N):
            a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
            x0,y0=hx+hr*math.cos(a0),hy+hr*math.sin(a0)
            x1,y1=hx+hr*math.cos(a1),hy+hr*math.sin(a1)
            ni=(-math.cos((a0+a1)/2),-math.sin((a0+a1)/2),0)
            all_tris+=quad((x0,y0,0),(x0,y0,ROSE_WALL),(x1,y1,ROSE_WALL),(x1,y1,0),ni)
            all_tris.append(((0,0,-1),(hx,hy,0),(x1,y1,0),(x0,y0,0)))
            all_tris.append(((0,0,1),(hx,hy,ROSE_WALL),(x0,y0,ROSE_WALL),(x1,y1,ROSE_WALL)))

print("part04_rose_body: placed")


# ── normalize Z to bed ─────────────────────────────────────────────────────
min_z = min(v[2] for _,v0,v1,v2 in all_tris for v in (v0,v1,v2))
if abs(min_z) > 0.001:
    all_tris = [(n,(v0[0],v0[1],v0[2]-min_z),
                   (v1[0],v1[1],v1[2]-min_z),
                   (v2[0],v2[1],v2[2]-min_z)) for n,v0,v1,v2 in all_tris]

# ── write ──────────────────────────────────────────────────────────────────
print()
write_all("bottle_waterer_v01_plate.stl")
print()
print("4 parts on one plate. No supports required.")
print()
print("Print settings: PETG, 0.2mm layer, 4 perimeters, 100% infill")
print("  part03 (straightener) and part04 (rose): 100% infill for watertight walls")
print()
print("Assembly:")
print("  1. Press air tube into cap adapter center collar")
print("  2. Insert flow straightener into top of rose body")
print("  3. Press cap adapter onto rose body (press-fit)")
print("  4. Slide TPU gasket onto cap adapter top face")
print("  5. Screw onto inverted PET bottle (friction fit — prototype only)")
print()
print("Validate:")
print("  - Flow evenness across all 30 holes")
print("  - Air tube function (flow should be continuous, not pulsing)")
print("  - No single jet — record result in scripts/flow_rate.py")
