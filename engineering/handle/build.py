"""Rolled-ribbon handle R1 (owner-approved look 'idea 1', from ChatGPT's concept/a-frame-tray.js).

Frame: same as the tray (mm, +Y forward, tray deck bottom z=0, deck top z=14, deck sides x=+/-156).
Appearance only; NOT for lifting the PC.

Parts
- 04_handle_side_L / _R : one flat 10 mm plate per side = tray-edge rail + leaning rear upright +
  slim front diagonal, all one outline with R7 inside fillets. Rail sits flush against the deck side
  (top and bottom flush with the deck) and bolts on with 3 x M4x16 button heads, flush in recesses,
  into captive nuts already in the tray. Printed standing on the rail underside (hidden face).
- 05_handle_grip : the rolled top (two R42 shoulders + flat grip), printed lying on its rear edge.
  Bonded to the side uprights on a 4 mm tongue-and-slot (CA gel or 2-part epoxy), so the whole
  handle becomes one piece that bolts to the tray. The bond line sits on a straight section just
  below each shoulder.

Concept-frame -> tray-frame: z_tray = z_concept + 17 (concept deck top -3 == tray deck top 14).
"""
from pathlib import Path
import math, sys
import cadquery as cq
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]/'print'/'02_handle'
OUT.mkdir(parents=True, exist_ok=True)

T = 10.0                      # ribbon thickness (concept 6 mm; 10 mm for flush M4 heads + bond tongue)
X_IN = 156.0                  # inner face = deck side face
XC = X_IN + T/2               # ribbon mid-plane, x = +/-161
CROWN_Z = 236.0               # ribbon mid-surface at the top (concept 219 + 17)
R_SH = 42.0                   # shoulder bend radius (concept)
Y0, Z0 = -114.0, 17.0         # lean line base point (concept centerY at z_c = 0)
SLOPE = (-58.68 + 114.0) / 219.0          # concept: centre moves 55.3 mm forward over 219 mm
LEAN = math.atan(SLOPE)                    # ~14.2 deg
D = (math.sin(LEAN), math.cos(LEAN))       # (y, z) unit vector up the lean line
N = (math.cos(LEAN), -math.sin(LEAN))      # (y, z) unit normal, points forward/down
W_TOP = (CROWN_Z - Z0) / D[1]              # lean-line distance to the crown
W_JOINT = W_TOP - R_SH - 6.0               # bond face: 6 mm below the shoulder tangent
HANDLE_Y = (-118, 0, 98)                   # must match engineering/tray/build.py
HANDLE_Z = 7.0
TONGUE = (4.0, 18.0, 12.0)                 # x thickness, width across band, length along lean

def hw(w):
    """Half-width of the upright band (concept: 15 + 9 (1-f)^2, f = z_c / crown)."""
    zc = Z0 + w*D[1] - 17.0
    f = min(max(zc/219.0, 0.0), 1.0)
    return 15 + 9*(1-f)**2

def lean_pt(w, s=0.0):
    return (Y0 + w*D[0] + s*N[0], Z0 + w*D[1] + s*N[1])

def side_profile():
    w0 = -12.0
    ws = [w0 + i*(W_JOINT-w0)/60 for i in range(61)]
    left = [lean_pt(w, -hw(w)) for w in ws]
    right = [lean_pt(w, +hw(w)) for w in ws][::-1]
    web = Polygon(left + right)
    diag = LineString([(113, 14), (-87, 124)]).buffer(8, quad_segs=16)
    rail = box(-145, 0, 119, 14)
    shape = unary_union([web, diag, rail])
    shape = shape.buffer(7, quad_segs=16).buffer(-7, quad_segs=16)      # R7 inside fillets
    shape = shape.buffer(-2, quad_segs=8).buffer(2, quad_segs=8)        # R2 outside rounds
    # restore exact flat rail underside / top and a flat bond face
    shape = shape.intersection(box(-200, 0, 200, 400))
    jy, jz = lean_pt(W_JOINT)
    cut = Polygon([lean_pt(W_JOINT, -60), lean_pt(W_JOINT, 60), lean_pt(W_JOINT+80, 60), lean_pt(W_JOINT+80, -60)])
    shape = shape.difference(cut)
    return shape

def to_wp(poly, plane):
    pts = list(poly.exterior.coords)[:-1]
    wp = cq.Workplane(plane).polyline(pts).close()
    for hole in poly.interiors:
        wp = wp.polyline(list(hole.coords)[:-1]).close()
    return wp

def side(sx):
    prof = side_profile().simplify(0.03)                # <=0.03 mm from the true curve; keeps OCC fillets stable
    s = to_wp(prof, 'YZ').extrude(T)                    # occupies x 0..T
    s = s.edges('|X').fillet(0.8)                       # blend the polyline facets of the outline
    s = s.faces('>X').edges().fillet(1.5)               # outer (show) face edges
    try:
        s = s.faces('<X').edges().chamfer(0.6)          # inner face edges: small chamfer (seen only from inside)
    except Exception:
        print('note: inner-face edge fillet skipped (OCC could not build it)')
    # tongue on the bond face, centred in thickness
    t = cq.Workplane('XY').box(TONGUE[0], TONGUE[1], TONGUE[2])
    t = t.rotate((0,0,0), (1,0,0), -math.degrees(LEAN))
    jy, jz = lean_pt(W_JOINT + TONGUE[2]/2 - 0.5)
    s = s.union(t.translate((T/2, jy, jz)))
    # M4 bolt holes + flush head recesses on the outer face (x = T)
    for y in HANDLE_Y:
        s = s.cut(cq.Workplane('YZ').center(y, HANDLE_Z).circle(2.25).extrude(T+2).translate((-1,0,0)))
        s = s.cut(cq.Workplane('YZ').center(y, HANDLE_Z).circle(7.6/2).extrude(3.9+1).translate((T-3.9,0,0)))
    if sx < 0:
        s = s.mirror('YZ')                              # outer face now at x = -T
        s = s.translate((-X_IN, 0, 0))
    else:
        s = s.translate((X_IN, 0, 0))
    return s

def grip():
    # U in the leaning plane: local u = x, w along the lean line, v across the band (thickness of print)
    u_leg = XC
    w_leg0 = W_JOINT; w_c = W_TOP
    r_out, r_in = R_SH + T/2, R_SH - T/2
    sk = (cq.Workplane('XY')
          .moveTo(u_leg + T/2, w_leg0)
          .lineTo(u_leg + T/2, w_c - R_SH)
          .radiusArc((u_leg - R_SH, w_c + T/2), -r_out)
          .lineTo(-(u_leg - R_SH), w_c + T/2)
          .radiusArc((-(u_leg + T/2), w_c - R_SH), -r_out)
          .lineTo(-(u_leg + T/2), w_leg0)
          .lineTo(-(u_leg - T/2), w_leg0)
          .lineTo(-(u_leg - T/2), w_c - R_SH)
          .radiusArc((-(u_leg - R_SH), w_c - T/2), r_in)
          .lineTo(u_leg - R_SH, w_c - T/2)
          .radiusArc((u_leg - T/2, w_c - R_SH), r_in)
          .lineTo(u_leg - T/2, w_leg0)
          .close())
    width = 2*hw(W_TOP)                               # ~30 mm band
    g = sk.extrude(width).translate((0, 0, -width/2))  # local: x=u, y=w, z=v
    try:
        g = g.edges('not |Z').fillet(1.5)            # match the side plates' outer edge round
    except Exception:
        print('note: grip edge fillet skipped (OCC could not build it)')
    for su in (-1, 1):                                # bond slots in the leg ends
        slot = cq.Workplane('XY').box(TONGUE[0]+0.4, TONGUE[2]+0.5, TONGUE[1]+0.4).translate((su*u_leg, w_leg0 + (TONGUE[2]+0.5)/2 - 0.01, 0))
        g = g.cut(slot)
    return g          # print orientation: lies on z = -width/2 (the rear edge), no supports

def grip_assembled():
    """Grip moved into the tray frame (for checks/preview)."""
    g = grip()
    # local (u, w, v) -> tray (x, y, z): x=u, (y,z) = base + w*D + v*N
    ang = math.degrees(math.atan2(D[1], D[0]))       # rotate local +y (w) onto D in the YZ plane
    g = g.rotate((0,0,0), (1,0,0), ang)     # local +y (w) -> D, local +z (v) -> -N
    return g.translate((0, Y0, Z0))

def save(name, wp):
    v = wp.val()
    assert v.isValid() and len(wp.solids().vals()) == 1, name
    cq.exporters.export(wp, str(OUT/(name+'.step')))
    cq.exporters.export(wp, str(OUT/(name+'.stl')), tolerance=.04, angularTolerance=.1)
    # OCC leaves a few zero-length edges where fillet blends meet; weld them so slicers get a closed mesh
    import trimesh
    m = trimesh.load(OUT/(name+'.stl')); m.merge_vertices(digits_vertex=3)
    m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices()
    if not m.is_watertight:      # a few 0.1-0.2 mm slivers where the R1.5 edge blends end: close them
        import pymeshfix
        f = pymeshfix.MeshFix(m.vertices, m.faces); f.repair()
        fixed = trimesh.Trimesh(f.points, f.faces)
        assert abs(fixed.volume - v.Volume()) / v.Volume() < 0.01, name + ' repair changed the volume'
        m = fixed
    assert m.is_watertight, name + ' STL not watertight'
    m.export(OUT/(name+'.stl'))
    bb = v.BoundingBox()
    print(f'{name}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, {v.Volume()/1000:.1f} cm3')
    return v

if __name__ == '__main__':
    L = side(-1); Rr = side(1)
    save('04_handle_side_L', L); save('04_handle_side_R', Rr)
    # print orientation: on its rear band edge (faces the cable side, least seen), turned 30 deg so the
    # 332 mm part fits the 325 x 320 H2C plate (footprint ~314 x 212)
    g = grip().translate((0, 0, 2*hw(W_TOP)/2)).rotate((0,0,0), (0,0,1), 30)
    save('05_handle_grip', g)
    cq.exporters.export(grip_assembled(), str(OUT/'_grip_in_tray_frame.stl'), tolerance=.1)
