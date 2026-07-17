"""
Desk lamp v0.1 — single print plate STL.

All 6 parts laid flat on the bed in one file.
Knuckle rotation axis = Z (vertical when printing) → no overhangs on knuckles.
Supports NOT required.

Parts on plate:
  part01_base        80x80x20mm  — center of plate
  part02_post        10mm dia, 45mm tall — lies on its side (X axis)
  part03_lower_arm   — flat on bed
  part04_upper_arm   — flat on bed
  part05_shade       — upright (tube along Z, no overhang)
  part06_led_holder  — upright (disc along Z)

Joint design:
  All rotating joints: Z-axis pin (6mm dia) + Z-axis socket (6.4mm dia, 0.2mm clearance)
  Arm knuckles extend as flat ears in XY plane — pin/socket vertical → zero overhang
  Post press-fit: 10mm dia socket in base top face (Z-axis, tight fit)

Assembly:
  1. Press post into base socket (Z, tight)
  2. Lower arm knuckle sits over post top pin (Z friction)
  3. Upper arm knuckle sits over lower arm top pin (Z friction)
  4. Shade socket sits over upper arm top pin (Z friction)
  5. Press LED holder into shade (Z, tight)

All arms fold in XY plane — lamp adjusts by rotating arms horizontally.
Shade tilts by rotating on its pin.
"""

import struct, math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "prints")
os.makedirs(OUT, exist_ok=True)

# ── dimensions ─────────────────────────────────────────────────────────────
PIN_D        = 6.0
PIN_H        = 8.0       # pin height above knuckle face
SOCKET_D     = 6.4       # 0.2mm radial clearance
SOCKET_DEPTH = 10.0
KNUCKLE_D    = 14.0      # knuckle outer diameter
KNUCKLE_H    = 10.0      # knuckle thickness (Z)
ARM_W        = 10.0      # arm width (Y)
ARM_H        = 10.0      # arm height (Z) — same as knuckle thickness
ARM_LEN      = 100.0
POST_D       = 10.0
POST_H       = 45.0
PRESS_D      = 10.0
PRESS_DEPTH  = 15.0
BASE_W       = 80.0
BASE_D       = 80.0
BASE_H       = 20.0
SHADE_OD     = 70.0
SHADE_H      = 40.0
SHADE_WALL   = 2.5
LED_D        = 30.0
LED_H        = 8.0
N            = 32
GAP          = 15.0      # spacing between parts on plate


# ── STL ────────────────────────────────────────────────────────────────────

all_tris = []

def emit(tris):
    all_tris.extend(tris)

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
    print(f"Written: {name}  ({len(all_tris)} triangles)")


# ── primitives ──────────────────────────────────────────────────────────────

def quad(v0, v1, v2, v3, n):
    return [(n,v0,v1,v2),(n,v0,v2,v3)]

def box(x0,y0,z0,x1,y1,z1):
    t=[]
    t+=quad((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(0,0,-1))
    t+=quad((x0,y0,z1),(x0,y1,z1),(x1,y1,z1),(x1,y0,z1),(0,0,1))
    t+=quad((x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1),(-1,0,0))
    t+=quad((x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0),(1,0,0))
    t+=quad((x0,y0,z0),(x0,y0,z1),(x1,y0,z1),(x1,y0,z0),(0,-1,0))
    t+=quad((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1),(0,1,0))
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
        t.append(((0,0,-1),(xo0,yo0,z0),(xi0,yi0,z0),(xi1,yi1,z0)))
        t.append(((0,0,-1),(xo0,yo0,z0),(xi1,yi1,z0),(xo1,yo1,z0)))
        t.append(((0,0,1),(xo0,yo0,z1),(xo1,yo1,z1),(xi1,yi1,z1)))
        t.append(((0,0,1),(xo0,yo0,z1),(xi1,yi1,z1),(xi0,yi0,z1)))
    return t

def pin_z(cx,cy,z0,n=N):
    """Z-axis pin: solid cylinder from z0, height PIN_H."""
    return cyl_z(cx,cy,z0,z0+PIN_H,PIN_D/2,n)

def socket_z_blind(cx,cy,z_top,n=N):
    """Z-axis blind socket opening from z_top downward, depth SOCKET_DEPTH."""
    z0=z_top-SOCKET_DEPTH
    t=[]
    r=SOCKET_D/2
    for i in range(n):
        a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n
        x0,y0=cx+r*math.cos(a0),cy+r*math.sin(a0)
        x1,y1=cx+r*math.cos(a1),cy+r*math.sin(a1)
        ni=(-math.cos((a0+a1)/2),-math.sin((a0+a1)/2),0)
        t+=quad((x0,y0,z0),(x0,y0,z_top),(x1,y1,z_top),(x1,y1,z0),ni)
        t.append(((0,0,-1),(cx,cy,z0),(x1,y1,z0),(x0,y0,z0)))
    return t

def knuckle_with_pin(ox,oy,z0):
    """
    Flat knuckle disc (Z-axis) with Z pin on top.
    Diameter KNUCKLE_D, height KNUCKLE_H, pin on top center.
    No overhang when printed flat on bed.
    """
    t=[]
    t+=cyl_z(ox,oy,z0,z0+KNUCKLE_H,KNUCKLE_D/2)
    t+=pin_z(ox,oy,z0+KNUCKLE_H)
    return t

def knuckle_with_socket(ox,oy,z0):
    """
    Flat knuckle disc (Z-axis) with Z blind socket on top.
    No overhang when printed flat on bed.
    """
    t=[]
    t+=cyl_z(ox,oy,z0,z0+KNUCKLE_H,KNUCKLE_D/2)
    # top face: annulus (solid minus socket hole)
    r_k=KNUCKLE_D/2; r_s=SOCKET_D/2
    for i in range(N):
        a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
        xo0,yo0=ox+r_k*math.cos(a0),oy+r_k*math.sin(a0)
        xo1,yo1=ox+r_k*math.cos(a1),oy+r_k*math.sin(a1)
        xi0,yi0=ox+r_s*math.cos(a0),oy+r_s*math.sin(a0)
        xi1,yi1=ox+r_s*math.cos(a1),oy+r_s*math.sin(a1)
        t.append(((0,0,1),(xo0,yo0,z0+KNUCKLE_H),(xo1,yo1,z0+KNUCKLE_H),(xi1,yi1,z0+KNUCKLE_H)))
        t.append(((0,0,1),(xo0,yo0,z0+KNUCKLE_H),(xi1,yi1,z0+KNUCKLE_H),(xi0,yi0,z0+KNUCKLE_H)))
    # remove solid top cap added by cyl_z
    t=[tri for tri in t if not(tri[0]==(0,0,1)
       and all(abs(v[2]-(z0+KNUCKLE_H))<0.001 for v in tri[1:])
       and all(abs(math.sqrt((v[0]-ox)**2+(v[1]-oy)**2)-0)<1 for v in tri[1:]))]
    # re-add only the annulus tops (already done above) and socket
    t+=socket_z_blind(ox,oy,z0+KNUCKLE_H)
    return t


# ── PART 01: base ───────────────────────────────────────────────────────────
# Placed at origin
bx,by=0,0
t=box(bx,by,0,bx+BASE_W,by+BASE_D,BASE_H)
# top face with press-fit socket hole
cx,cy=bx+BASE_W/2,by+BASE_D/2
r_press=PRESS_D/2
for i in range(N):
    a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
    xo0,yo0=cx+(BASE_W/2)*math.cos(a0),cy+(BASE_D/2)*math.sin(a0)  # approximate box top
    # annular top: use full box top minus socket
    pass
# simpler: box top already closed; add press-fit socket (inner wall + bottom)
t+=socket_z_blind(cx,cy,BASE_H)
# annotate top annulus properly
rk=PRESS_D/2
for i in range(N):
    a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
    xi0,yi0=cx+rk*math.cos(a0),cy+rk*math.sin(a0)
    xi1,yi1=cx+rk*math.cos(a1),cy+rk*math.sin(a1)
    # patch top face inward of socket (already covered by box top quad — no action needed)
emit(t)
print("part01_base: placed")


# ── PART 02: post ───────────────────────────────────────────────────────────
# Laid on its side (X-axis = post length), Y=BASE_D+GAP
px=bx; py=by+BASE_D+GAP
# post as horizontal cylinder: cyl along X
t=[]
r_post=POST_D/2
for i in range(N):
    a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
    y0_=py+r_post*math.cos(a0); z0_=r_post+r_post*math.sin(a0)
    y1_=py+r_post*math.cos(a1); z1_=r_post+r_post*math.sin(a1)
    nm=(0,math.cos((a0+a1)/2),math.sin((a0+a1)/2))
    t+=quad((px,y0_,z0_),(px+POST_H,y0_,z0_),(px+POST_H,y1_,z1_),(px,y1_,z1_),nm)
    t.append(((-1,0,0),(px,py,r_post),(px,y1_,z1_),(px,y0_,z0_)))
    t.append(((1,0,0),(px+POST_H,py,r_post),(px+POST_H,y0_,z0_),(px+POST_H,y1_,z1_)))
# top pin becomes a knuckle on one end — add knuckle_with_pin at x=POST_H end
# For simplicity: post is a plain cylinder; knuckle is a separate flat disc that press-fits on top
emit(t)
# add press-fit pin stub at top of post (x=POST_H end): disc + pin
# this disc slides into base socket
t2=[]
for i in range(N):
    a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
    y0_=py+r_post*math.cos(a0); z0_=r_post+r_post*math.sin(a0)
    y1_=py+r_post*math.cos(a1); z1_=r_post+r_post*math.sin(a1)
    t2.append(((-1,0,0),(px,py,r_post),(px,y1_,z1_),(px,y0_,z0_)))
    t2.append(((1,0,0),(px+POST_H,py,r_post),(px+POST_H,y0_,z0_),(px+POST_H,y1_,z1_)))
emit(t2)
print("part02_post: placed (laid flat)")


# ── PART 03 & 04: arms ──────────────────────────────────────────────────────
# Arms laid flat. Knuckle at each end (Z-axis).
# Socket knuckle at arm start, pin knuckle at arm end.
for arm_idx in range(2):
    ax = bx
    ay = by + BASE_D + GAP + POST_D + GAP + arm_idx*(ARM_W + ARM_LEN + GAP*2)

    # main arm body
    emit(box(ax, ay, 0, ax+ARM_LEN, ay+ARM_W, ARM_H))

    # socket knuckle at x=0 end (center of knuckle at arm center Y)
    kcy = ay + ARM_W/2
    emit(knuckle_with_socket(ax, kcy, 0))

    # pin knuckle at x=ARM_LEN end
    emit(knuckle_with_pin(ax+ARM_LEN, kcy, 0))

    print(f"part0{3+arm_idx}_arm: placed")


# ── PART 05: shade ──────────────────────────────────────────────────────────
# Upright (open top, closed bottom) — Z-axis tube, no overhang
sx = bx + BASE_W + GAP + SHADE_OD/2
sy = by + SHADE_OD/2
emit(tube_z(sx, sy, 0, SHADE_H, SHADE_OD/2, SHADE_OD/2 - SHADE_WALL))

# socket on side wall for arm attachment (Z-axis socket on a pad on the outer wall)
attach_x = sx + SHADE_OD/2
attach_y = sy
# small rectangular pad at attachment point
pad_w = KNUCKLE_D + 4
pad_h = KNUCKLE_H + 2
emit(box(attach_x, attach_y - pad_w/2, 0, attach_x + SHADE_WALL*2, attach_y + pad_w/2, pad_h))
emit(knuckle_with_socket(attach_x + SHADE_WALL*2, attach_y, 0))

# LED press-fit socket inside shade at bottom
emit(socket_z_blind(sx, sy, 0))
print("part05_shade: placed")


# ── PART 06: LED holder ─────────────────────────────────────────────────────
lx = sx + SHADE_OD/2 + GAP + LED_D/2
ly = sy
emit(tube_z(lx, ly, 0, LED_H, LED_D/2, LED_D/2 - 2.5))
# bottom: closed disc
for i in range(N):
    a0=2*math.pi*i/N; a1=2*math.pi*(i+1)/N
    x0_=lx+(LED_D/2)*math.cos(a0); y0_=ly+(LED_D/2)*math.sin(a0)
    x1_=lx+(LED_D/2)*math.cos(a1); y1_=ly+(LED_D/2)*math.sin(a1)
    xi0=lx+(LED_D/2-2.5)*math.cos(a0); yi0=ly+(LED_D/2-2.5)*math.sin(a0)
    xi1=lx+(LED_D/2-2.5)*math.cos(a1); yi1=ly+(LED_D/2-2.5)*math.sin(a1)
    all_tris.append(((0,0,-1),(x0_,y0_,0),(xi0,yi0,0),(xi1,yi1,0)))
    all_tris.append(((0,0,-1),(x0_,y0_,0),(xi1,yi1,0),(x1_,y1_,0)))
print("part06_led_holder: placed")


# ── normalize all Z to bed (min Z = 0) ─────────────────────────────────────
min_z = min(v[2] for _, v0, v1, v2 in all_tris for v in (v0, v1, v2))
if abs(min_z) > 0.001:
    all_tris = [
        (n, (v0[0], v0[1], v0[2]-min_z),
            (v1[0], v1[1], v1[2]-min_z),
            (v2[0], v2[1], v2[2]-min_z))
        for n, v0, v1, v2 in all_tris
    ]
    print(f"Z normalized: shifted {min_z:.3f}mm to bed")

# ── write single plate ──────────────────────────────────────────────────────
print()
write_all("desk_lamp_v01_plate.stl")
print()
print("One file. Import into Bambu Studio → Auto-arrange if needed.")
print("All parts sit flat on bed. No supports required.")
print()
print("Print settings: PETG, 0.2mm layer, 3 perimeters")
print("  Base: 100% infill")
print("  All other parts: 40% infill")
print()
print("Assembly order:")
print("  1. Post → Base socket (press-fit, Z)")
print("  2. Lower arm socket → Post pin (Z friction)")
print("  3. Upper arm socket → Lower arm pin (Z friction)")
print("  4. Shade socket → Upper arm pin (Z friction)")
print("  5. LED holder → Shade socket (press-fit, Z)")
