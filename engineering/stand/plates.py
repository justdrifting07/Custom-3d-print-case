"""Pack print set 3 onto as few H2C plates as possible (325 x 320). Parts keep their print
orientation (only spun about Z). Footprints are checked with convex outlines (conservative), >= 4 mm apart
(the pillar's 5 mm brim gets 8 mm). The right floor nests inside the L of the right walls: it is
checked against the walls' outline at floor height only (z < 6), where they actually meet."""
import math, numpy as np, trimesh
from pathlib import Path
from shapely.ops import unary_union
from shapely.geometry import box as sbox, MultiPoint
from trimesh.path.polygons import projected
ROOT = Path(__file__).resolve().parents[2]
P = ROOT/'print'/'03_stand'; OUT = ROOT/'print'/'03_stand'/'plates'; OUT.mkdir(exist_ok=True)
W, H = 325.0, 320.0
def load(n, rotz=0):
    m = trimesh.load(P/(n+'.stl'))
    if rotz: m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rotz), (0, 0, 1)))
    m.apply_translation(-m.bounds[0] * [1, 1, 0]); return m
def outline(m, zmax=None):
    if zmax is None: return MultiPoint(m.vertices[:, :2]).convex_hull   # conservative
    s = m.section(plane_origin=[0, 0, zmax], plane_normal=[0, 0, 1]); p, _ = s.to_planar()
    return unary_union(list(p.polygons_full)).buffer(0)

def plate(name, items, gaps=None):
    """items: (label, part, rotz, x, y) placed by bbox min corner"""
    placed = []
    for label, n, rz, x, y in items:
        m = load(n, rz); m.apply_translation((x, y, 0)); placed.append((label, n, m))
    lim = sbox(2, 2, W-2, H-2)
    for label, n, m in placed:
        b = m.bounds; extra = 5 if n == '11_pillar' else 0
        assert b[0][0]-extra >= 2 and b[0][1]-extra >= 2 and b[1][0]+extra <= W-2 and b[1][1]+extra <= H-2, (name, label, b)
    for i in range(len(placed)):
        for j in range(i+1, len(placed)):
            (la, na, ma), (lb, nb, mb) = placed[i], placed[j]
            nest = {na, nb} == {'15_right_walls', '16_right_floor'}
            oa = outline(ma, 2.5 if nest and na == '15_right_walls' else None)
            ob = outline(mb, 2.5 if nest and nb == '15_right_walls' else None)
            need = 8 if '11_pillar' in (na, nb) else 4
            d = oa.distance(ob); assert d >= need, (name, la, lb, round(d, 1))
    sc = trimesh.Scene()
    for label, n, m in placed: sc.add_geometry(m, node_name=label, geom_name=label)
    sc.export(OUT/(name+'.3mf'))
    print(name, [l for l, _, _ in placed], 'max height', round(max(m.bounds[1][2] for _, _, m in placed), 1))
    return placed

# A: structural, 0.20 mm
plate('plate_A_base_and_dowels', [('10_base', '10_base', 0, 12, 4)] +
      [(f'13_dock_dowel_{k+1}', '13_dock_dowel', 0, 20+k*16, 290) for k in range(6)])
# B: structural, 0.20 mm. Pillar laid along X beside nothing tall; it stands up (282 tall).
plate('plate_B_dock_and_pillar', [('12_dock', '12_dock', 0, 10, 4),
                                  ('11_pillar', '11_pillar', 90, 30, 185)])
# C: look settings. Right walls with the lower shelf nested inside the L, both left shelves and the panel blank beside.
plate('plate_C_walls_floor_shelves_panel', [('15_right_walls', '15_right_walls', 0, 4, 4),
      ('16_right_floor', '16_right_floor', 0, 4+17, 4+17),
      ('14_left_shelf_low', '14_left_shelf_low', 0, 215, 4),
      ('14_left_shelf_high', '14_left_shelf_high', 0, 215, 88),
      ('18_panel_blank', '18_panel_blank', 0, 230, 176)])
# D: look settings
plate('plate_D_psu_shelf', [('17_psu_shelf', '17_psu_shelf', 90, 40, 70)])
