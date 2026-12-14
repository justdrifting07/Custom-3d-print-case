"""Stand (pedestal) and shelves R1, from look rev D (owner approved 2026-12-14).

WORLD frame (this file): mm, z up from the base underside, +Y = front, +X = CPU end of the board
(the owner's LEFT when standing in front of the case). This is the corrected (mirrored) frame:
the printed tray STL is already in it.

Tray frame -> world: p_w = Rx(-15 deg) * (p_t - (0,0,14)) + (0,0,TRAY_Z)   (deck top at TRAY_Z at y=0)

Parts (all in world position in assembly/, print-oriented copies in print/03_stand/)
  10 base           300 x 256 x 14, rod nuts + washers recessed underneath, pillar seat pocket
  11 pillar         62 x 140 U-section open at the back, 282 tall, M5 rods inside the side walls
  12 dock           wedge on the pillar top + two tapered outrigger rails, bolts to all 6 tray dock points
  13 dock dowels x6 printed rings that locate the dock in the tray's 10 mm counterbores (carry the
                    15 deg downhill shear in bearing, not through the bolts)
  14 left shelf x2  cantilevered off the pillar's +X face (gusset in compression, 2 x M4 against tipping)
  15 right walls    L-shaped outer + rear wall, bolted to the base, carries both right-hand shelves
  16 right floor    lower right shelf, rests on ledges
  17 PSU shelf      rests on the walls and a pillar corbel, 4 x M4 into the walls
  18 panel blank    fills the control-panel window until the switches are bought

Assumed (not measured): PSU 150 x 150 x 86 (MSI spec sheet size), tray-on-dock loads from docs/structure.md.
Fastener sizes: docs/fasteners.md (coupon-tested).
"""
from pathlib import Path
import math, sys, json
import cadquery as cq
import trimesh
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'print'/'03_stand'; OUT.mkdir(parents=True, exist_ok=True)
ASM = ROOT/'engineering'/'stand'/'assembly'; ASM.mkdir(parents=True, exist_ok=True)

TILT, TRAY_Z = 15.0, 346.0
C, S = math.cos(math.radians(TILT)), math.sin(math.radians(TILT))

# fasteners (docs/fasteners.md)
M3H, M4H, M5H = 3.4, 4.5, 5.5
M3HEX, M4HEX, M5HEX = 5.8, 7.3, 8.3
M4REC_D, M4REC_H = 7.6, 3.9
M4NUT_SLOT = 3.0          # 2.7 nut + 0.3
M5NUT, M5WASH = 3.6, 1.0

# layout
BASE_T = 14.0
PX0, PX1, PY0, PY1 = 19.0, 81.0, -70.0, 70.0          # pillar footprint
SIDE_T, FRONT_T = 10.0, 6.0
PIL_Z0, PIL_Z1 = BASE_T - 2.0, 294.0                    # sits 2 mm deep in the base pocket
ROD_XY = [(24.0, -55.0), (76.0, -55.0)]                 # M5 rods, centred in the side walls
SHELF_F = [72.0, 180.0]                                 # left shelf floor tops
SHELF_BOLT_Y = [-25.0, 45.0]
RX0, RX1 = -150.0, 17.0                                 # right unit
SY0, SY1 = -126.0, 110.0                                # shelf depth (front open)
LOW_TOP, PSU_Z = 36.0, 136.0                            # right lower floor top, PSU shelf underside
PSU_T = 8.0
PSU_C = (-66.0, -38.0); PSU_W = 150.0; PSU_H = 86.0
PANEL = dict(x0=38.0, x1=62.0, z0=157.0, z1=273.0)      # window in the pillar front wall
DOCK_PTS = [(128, -67), (128, 60), (12, -67), (12, 60)]  # tray frame (mirrored R2), frozen
OUTRIG = [(-142, -67), (-142, 60)]

def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane('XY').box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
def cylz(x, y, d, z0, z1):
    return cq.Workplane('XY').center(x, y).circle(d/2).extrude(z1-z0).translate((0, 0, z0))
def cylx(y, z, d, x0, x1):
    return cq.Workplane('YZ').center(y, z).circle(d/2).extrude(x1-x0).translate((x0, 0, 0))
def cyly(x, z, d, y0, y1):
    return cq.Workplane('XZ').center(x, z).circle(d/2).extrude(-(y1-y0)).translate((0, y0, 0))
def hexz(x, y, af, z0, z1):
    return cq.Workplane('XY').center(x, y).polygon(6, af/math.cos(math.pi/6)).extrude(z1-z0).translate((0, 0, z0))
def hexx(y, z, af, x0, x1):
    return cq.Workplane('YZ').center(y, z).polygon(6, af/math.cos(math.pi/6)).extrude(x1-x0).translate((x0, 0, 0))
def prism_xz(pts, y0, y1):
    """polygon in the XZ plane, extruded from y0 to y1"""
    return cq.Workplane('XZ').polyline(pts).close().extrude(-(y1-y0)).translate((0, y0, 0))
def prism_yz(pts, x0, x1):
    return cq.Workplane('YZ').polyline(pts).close().extrude(x1-x0).translate((x0, 0, 0))
def to_world(w):
    return w.translate((0, 0, -14)).rotate((0, 0, 0), (1, 0, 0), -TILT).translate((0, 0, TRAY_Z))
def tray_pt(x, y, z):
    return (x, y*C + (z-14)*S, -y*S + (z-14)*C + TRAY_Z)

def perf(w, axis, u0, u1, v0, v1, a0, a1, keep=(), d=5.0, pitch=8.0, margin=8.0):
    """cut whole round holes on a grid. axis = hole direction ('x','y','z'); (u,v) the other two
    coords in xyz order; keep = list of (u,v,r) zones to skip."""
    nu = int((u1-u0-2*margin-d)//pitch)+1; nv = int((v1-v0-2*margin-d)//pitch)+1
    if nu < 1 or nv < 1: return w
    ou = (u0+u1)/2-(nu-1)*pitch/2; ov = (v0+v1)/2-(nv-1)*pitch/2
    pts = [(ou+i*pitch, ov+j*pitch) for i in range(nu) for j in range(nv)]
    pts = [p for p in pts if all(math.hypot(p[0]-ku, p[1]-kv) > kr+d/2 for ku, kv, kr in keep)]
    if not pts: return w
    if axis == 'z':
        tool = cq.Workplane('XY').pushPoints(pts).circle(d/2).extrude(a1-a0).translate((0, 0, a0))
    elif axis == 'x':
        tool = cq.Workplane('YZ').pushPoints(pts).circle(d/2).extrude(a1-a0).translate((a0, 0, 0))
    else:
        tool = cq.Workplane('XZ').pushPoints(pts).circle(d/2).extrude(-(a1-a0)).translate((0, a0, 0))
    return w.cut(tool)

PARTS = {}
def keep(name, w, n=1):
    sol = w.val()
    assert len(w.solids().vals()) == 1, (name, len(w.solids().vals()))
    assert sol.isValid(), name
    PARTS[name] = (w, n)
    return w

# ------------------------------------------------------------------ 11 pillar
def pillar():
    h = PIL_Z1 - PIL_Z0
    outer = box(PX0, PX1, PY0, PY1, PIL_Z0, PIL_Z1)
    outer = outer.edges('|Z and >Y').fillet(22).edges('|Z and <Y').fillet(3)
    chan = box(PX0+SIDE_T, PX1-SIDE_T, PY0-1, PY1-FRONT_T, PIL_Z0-1, PIL_Z1+1).edges('|Z and >Y').fillet(6)
    p = outer.cut(chan)
    # tie bars across the open back (stiffen the U, cable-tie points)
    for z in (74.0, 182.0, 262.0):
        p = p.union(box(PX0+SIDE_T-0.5, PX1-SIDE_T+0.5, PY0, PY0+6, z, z+6).edges('|X').fillet(2.5))
    # rods
    for x, y in ROD_XY:
        p = p.cut(cylz(x, y, 5.8, PIL_Z0-1, PIL_Z1+1))
    # left-shelf bolts: M4 along X through the +X wall, nut pockets on the channel face
    for F in SHELF_F:
        for y in SHELF_BOLT_Y:
            z = F + 30
            p = p.cut(cylx(y, z, M4H, PX1-SIDE_T-1, PX1+1)).cut(hexx(y, z, M4HEX, PX1-SIDE_T-0.01, PX1-SIDE_T+3.0))
    # corbels on the -X face for the right lower floor and the PSU shelf (45 deg under, prints standing)
    for top in (LOW_TOP-5.0, PSU_Z):          # lower floor is 5 thick -> rests at LOW_TOP-5
        p = p.union(prism_xz([(PX0+0.5, max(top-18, BASE_T+0.5)), (PX0-8, top-8), (PX0-8, top), (PX0+0.5, top)], -60, 60))
    # control-panel window in the front wall + nut pockets for the blank / future panel
    P = PANEL
    win = box(P['x0'], P['x1'], PY1-FRONT_T-1, PY1+1, P['z0'], P['z1']).edges('|Y').fillet(6)
    p = p.cut(win)
    for x, z in ((33.5, 162.0), (66.5, 268.0)):
        p = p.cut(cyly(x, z, M3H, PY1-FRONT_T-1, PY1-2.5)).cut(
            cq.Workplane('XZ').center(x, z).polygon(6, M3HEX/math.cos(math.pi/6)).extrude(-2.5).translate((0, PY1-FRONT_T-0.01, 0)))
    # soften the top and bottom outer edges a little
    return keep('11_pillar', p)

# ------------------------------------------------------------------ 10 base
BASE = dict(x0=-150, x1=150, y0=-136, y1=120)
WALL_FEET = [(-141.0, y) for y in (-95.0, 0.0, 85.0)] + [(x, -117.0) for x in (-100.0, -20.0)]
def base():
    b = box(BASE['x0'], BASE['x1'], BASE['y0'], BASE['y1'], 0, BASE_T).edges('|Z').fillet(40)
    b = b.edges('>Z').fillet(3).edges('<Z').fillet(1.0)
    b = b.cut(box(PX0-0.4, PX1+0.4, PY0-0.4, PY1+0.4, BASE_T-2, BASE_T+1).edges('|Z and >Y').fillet(22.4))
    for x, y in ROD_XY:
        b = b.cut(cylz(x, y, 5.8, -1, BASE_T+1)).cut(cylz(x, y, 13.0, -1, 9.0))   # washer + nut + 8 mm socket; rod span 4.4..300.8 needed
    for x, y in WALL_FEET:   # M4x20 up into the right walls' feet
        b = b.cut(cylz(x, y, M4H, -1, BASE_T+1)).cut(cylz(x, y, M4REC_D, -1, M4REC_H))
    return keep('10_base', b)

# ------------------------------------------------------------------ 12 dock (+13 dowels)
def dock():
    # tray frame: contact face z=0 (tray underside), everything below
    w = box(0, 135, -75, 85, -110, 0).edges('|Z').fillet(10).edges('>Z').fillet(1.0)
    rails = None
    for y in (-67.0, 60.0):
        r = prism_xz([(-152, 0), (4, 0), (4, -30), (-140, -14), (-152, -14)], y-10, y+10)
        r = r.edges('|Y').fillet(3).edges('|X').fillet(2)
        rails = r if rails is None else rails.union(r)
    w = w.union(rails)
    for x, y in DOCK_PTS + OUTRIG:
        w = w.cut(cylz(x, y, M4H, -120, 1)).cut(cylz(x, y, 10.0, -2.3, 1))          # dowel seat
        floor = -5.8                                                                  # M4x20 head bearing face
        w = w.cut(cylz(x, y, 9.0 if (x, y) in DOCK_PTS else 8.5, -130, floor))
    w = to_world(w)
    # flat bottom on the pillar (world z 292) with a 2 mm pocket for the pillar top
    w = w.intersect(box(-200, 200, -200, 200, PIL_Z1-2, 600))
    w = w.cut(box(PX0-0.4, PX1+0.4, PY0-0.4, PY1+0.4, PIL_Z1-3, PIL_Z1).edges('|Z and >Y').fillet(22.4))
    # M5 rods: through hole, washer + captive nut in a slot open to the hidden rear face, 4 mm stop above
    for x, y in ROD_XY:
        w = w.cut(cylz(x, y, 5.8, PIL_Z1-1, PIL_Z1+11))
        zw = PIL_Z1 + 2.0
        w = w.cut(box(x-5.2, x+5.2, -200, y+5.2, zw, zw+1.2))              # washer layer
        w = w.cut(box(x-M5HEX/2, x+M5HEX/2, -200, y+4.8, zw+1.2, zw+1.2+3.9))  # nut, flats on X
    return keep('12_dock', w)

def dowel():
    d = cylz(0, 0, 9.6, 0, 4.6).cut(cylz(0, 0, 4.7, -1, 6)).edges().chamfer(0.4)
    return keep('13_dock_dowel', d, 6)

# ------------------------------------------------------------------ 14 left shelf
def left_shelf(F):
    x0, x1 = PX1, 150.0
    fl = box(x0, x1, SY0, SY1, F-4, F).edges('|Z and >X').fillet(14)
    fl = perf(fl, 'z', x0+10, x1-4, SY0+4, SY1, F-5, F+1, keep=[(x0+12, y, 6) for y in SHELF_BOLT_Y])
    outer = prism_yz([(SY0, F-4), (SY1-12, F-4), (SY1, F+8), (SY1, F+46), (SY0, F+46)], x1-4, x1)
    outer = outer.edges('|X').fillet(3)
    outer = perf(outer, 'x', SY0+4, SY1, F, F+46, x1-5, x1+1)
    rear = box(x0+10, x1, SY0, SY0+4, F-4, F+46)
    rear = perf(rear, 'y', x0+10, x1-4, F, F+46, SY0-1, SY0+5)
    s = fl.union(outer).union(rear)
    # root flange against the pillar, from under the gusset to the wall top
    fla = box(x0, x0+8, SY0, PY1, F-30, F+46).edges('|X and >Y').fillet(6)
    s = s.union(fla)
    # concave gusset under the floor (compression against the pillar face)
    Rg = 26.0; cx, cz = x0+8+Rg, F-4-Rg
    arc = [(cx-Rg*math.cos(math.radians(t)), cz+Rg*math.sin(math.radians(t))) for t in range(0, 91, 6)]
    g = prism_xz([(x0+7.5, F-3.5)] + arc, SY0, 60)
    s = s.union(g)
    for y in SHELF_BOLT_Y:
        z = F + 30
        s = s.cut(cylx(y, z, M4H, x0-1, x0+9)).cut(cylx(y, z, M4REC_D, x0+8-M4REC_H, x0+9))
    return s

# ------------------------------------------------------------------ 15 right walls (L)
WALL_T = 4.0
PSU_BOSSES = [(-141.0, -90.0), (-141.0, 70.0), (-100.0, -117.0), (-20.0, -117.0)]
def right_walls():
    z0, z1 = BASE_T, PSU_Z
    outer = prism_yz([(SY0, z0), (SY1-4, z0), (SY1, z0+4), (SY1, z1-14), (SY1-14, z1), (SY0, z1)], RX0, RX0+WALL_T)
    rear = box(RX0, RX1, SY0, SY0+WALL_T, z0, z1)
    w = outer.union(rear).cut(box(RX0-1, RX0+14, SY0-1, SY0+14, z0-1, z1+1))
    ring = cylz(RX0+14, SY0+14, 28, z0, z1).cut(cylz(RX0+14, SY0+14, 20, z0-1, z1+1)).intersect(box(RX0, RX0+14, SY0, SY0+14, z0, z1))
    w = w.union(ring)
    adds, cuts = [], []
    # feet with captive M4 nuts (bolts come up through the base)
    for x, y in WALL_FEET:
        if x < -130:
            adds.append(box(RX0+2, x+6, y-8, y+8, z0, z0+16).edges('|Z and >X').fillet(2))
            cuts.append(box(x-M4HEX/2, x+10, y-M4HEX/2, y+M4HEX/2, z0+5, z0+5+M4NUT_SLOT))   # open to +X
        else:
            adds.append(box(x-8, x+8, SY0+2, y+6, z0, z0+16).edges('|Z and >Y').fillet(2))
            cuts.append(box(x-M4HEX/2, x+M4HEX/2, y-M4HEX/2, y+10, z0+5, z0+5+M4NUT_SLOT))   # open to +Y
        cuts.append(cylz(x, y, M4H, z0-1, z0+15))
    # ledges for the lower floor (45 deg underneath)
    lt = LOW_TOP - 5.0
    adds.append(prism_xz([(RX0+2, lt-10), (RX0+WALL_T+6, lt-2), (RX0+WALL_T+6, lt), (RX0+2, lt)], SY0+2, SY1-14))
    adds.append(prism_yz([(SY0+2, lt-10), (SY0+WALL_T+6, lt-2), (SY0+WALL_T+6, lt), (SY0+2, lt)], RX0+2, RX1-6))
    # top bosses with captive nuts for the PSU shelf
    for x, y in PSU_BOSSES:
        if x < -130:
            adds.append(prism_xz([(RX0+2, z1-27), (x+5, z1-14), (x+5, z1), (RX0+2, z1)], y-7, y+7))
            cuts.append(box(x-M4HEX/2, x+10, y-M4HEX/2, y+M4HEX/2, z1-9, z1-9+M4NUT_SLOT))
        else:
            adds.append(prism_yz([(SY0+2, z1-27), (y+5, z1-14), (y+5, z1), (SY0+2, z1)], x-7, x+7))
            cuts.append(box(x-M4HEX/2, x+M4HEX/2, y-M4HEX/2, y+10, z1-9, z1-9+M4NUT_SLOT))
        cuts.append(cylz(x, y, M4H, z1-15, z1+1))
    for a in adds: w = w.union(a)
    ko_x = [(y, z, 14) for x, y in WALL_FEET + PSU_BOSSES if x < -130 for z in ()]
    w = perf(w, 'x', SY0+10, SY1-4, z0+20, z1-26, RX0-1, RX0+WALL_T+1, keep=[(y, z0+8, 12) for x, y in WALL_FEET if x < -130])
    w = perf(w, 'y', RX0+10, RX1-4, z0+20, z1-26, SY0-1, SY0+WALL_T+1, keep=[(x, z0+8, 12) for x, y in WALL_FEET if x > -130])
    for c in cuts: w = w.cut(c)
    return keep('15_right_walls', w)

def right_floor():
    lt = LOW_TOP - 5.0
    f = box(RX0+WALL_T+0.4, RX1-0.4+2, SY0+WALL_T+0.4, SY1-14, lt, LOW_TOP)
    f = f.edges('|Z and >Y').fillet(10).edges('|Z and <X and <Y').fillet(10.6)
    f = perf(f, 'z', RX0+WALL_T+8, RX1-4, SY0+WALL_T+8, SY1-14, lt-1, LOW_TOP+1)
    return keep('16_right_floor', f)

def psu_shelf():
    z0, z1 = PSU_Z, PSU_Z + PSU_T
    s = box(RX0, RX1+2, SY0, SY1, z0, z1).edges('|Z and <X').fillet(14).edges('|Z and >X and >Y').fillet(6)
    keepz = [(x, y, 7) for x, y in PSU_BOSSES]
    s = perf(s, 'z', RX0+4, RX1, SY0+4, SY1, z0-1, z1+1, keep=keepz)
    for x, y in PSU_BOSSES:
        s = s.cut(cylz(x, y, M4H, z0-1, z1+1)).cut(cylz(x, y, M4REC_D, z1-M4REC_H, z1+1))
    # PSU corner locators (3 mm tall L lips, 0.6 mm clearance)
    cx, cy = PSU_C; h = PSU_W/2 + 0.6
    for sx in (-1, 1):
        for sy in (-1, 1):
            xa, xb = sorted((cx+sx*(h-15), cx+sx*(h+3))); ya, yb = sorted((cy+sy*h, cy+sy*(h+3)))
            s = s.union(box(xa, xb, ya, yb, z1-0.5, z1+3).edges('|Z').fillet(0.9))
            xa, xb = sorted((cx+sx*h, cx+sx*(h+3))); ya, yb = sorted((cy+sy*(h-15), cy+sy*(h+3)))
            s = s.union(box(xa, xb, ya, yb, z1-0.5, z1+3).edges('|Z').fillet(0.9))
    return keep('17_psu_shelf', s)

def panel_blank():
    P = PANEL; c = 0.3
    plug = box(P['x0']+c, P['x1']-c, PY1-FRONT_T, PY1, P['z0']+c, P['z1']-c).edges('|Y').fillet(5.7).faces('>Y').edges().fillet(0.8)
    back = box(PX0+SIDE_T+0.4, PX1-SIDE_T-0.4, PY1-FRONT_T-5, PY1-FRONT_T, 150, 280).edges('|Y').fillet(3)
    back = back.intersect(box(PX0+SIDE_T+0.4, PX1-SIDE_T-0.4, 0, PY1-FRONT_T, 140, 290).edges('|Z and >Y').fillet(5.6))
    p = plug.union(back)
    for x, z in ((33.5, 162.0), (66.5, 268.0)):
        p = p.cut(cyly(x, z, M3H, PY1-FRONT_T-6, PY1-FRONT_T+1))
    return keep('18_panel_blank', p)

pillar(); base(); dock(); dowel()
for i, F in enumerate(SHELF_F):
    keep(f'14_left_shelf_{"low" if i == 0 else "high"}', left_shelf(F))
right_walls(); right_floor(); psu_shelf(); panel_blank()

# ------------------------------------------------------------------ export
def print_orient(name, w):
    if name == '12_dock':   # back to tray frame, contact face (hidden) on the plate
        w = w.translate((0, 0, -TRAY_Z)).rotate((0, 0, 0), (1, 0, 0), TILT).translate((0, 0, 14)).rotate((0, 0, 0), (1, 0, 0), 180)
    elif name.startswith('14_left_shelf'):   # rear wall (back of the case) on the plate; every other face prints vertical
        w = w.rotate((0, 0, 0), (1, 0, 0), 90)
    elif name == '18_panel_blank':          # back face on the plate, visible front face up
        w = w.rotate((0, 0, 0), (1, 0, 0), 90)
    bb = w.val().BoundingBox()
    return w.translate((-(bb.xmin+bb.xmax)/2, -(bb.ymin+bb.ymax)/2, -bb.zmin))

info = {}
for name, (w, n) in PARTS.items():
    cq.exporters.export(w, str(ASM/(name+'.stl')), tolerance=.05, angularTolerance=.1)
    (ASM/'coarse').mkdir(exist_ok=True)   # light meshes for the web preview only
    v, f = w.val().tessellate(0.5, 0.8)
    trimesh.Trimesh(np.array([(p.x, p.y, p.z) for p in v]), np.array(f)).export(ASM/'coarse'/(name+'.stl'))
    pw = print_orient(name, w)
    cq.exporters.export(pw, str(OUT/(name+'.step')))
    cq.exporters.export(pw, str(OUT/(name+'.stl')), tolerance=.05, angularTolerance=.1)
    for f in (OUT/(name+'.stl'), ASM/(name+'.stl')):
        m = trimesh.load(f)
        if not m.is_watertight:          # tessellation slivers on the tilted cut: repair and confirm volume
            r = m.copy(); r.merge_vertices(digits_vertex=2); r.update_faces(r.nondegenerate_faces()); trimesh.repair.fill_holes(r)
            assert r.is_watertight and abs(r.volume - w.val().Volume())/w.val().Volume() < 0.002, (name, r.volume)
            r.export(f)
    bb = pw.val().BoundingBox()
    info[name] = dict(qty=n, print_size=[round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)],
                      volume_cm3=round(pw.val().Volume()/1000, 1))
    print(name, info[name])
json.dump(info, open(ASM/'parts.json', 'w'), indent=1)
