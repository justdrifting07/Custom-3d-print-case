"""Light meshes for the web preview: re-tessellate the print STEPs coarsely and put them back in
world position (matched to the full-resolution assembly STLs by bounding box)."""
import json, math, numpy as np, trimesh, cadquery as cq
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
P, A = ROOT/'print'/'03_stand', ROOT/'engineering'/'stand'/'assembly'
R = trimesh.transformations.rotation_matrix
inv = {'12_dock': R(math.radians(-15), (1, 0, 0)) @ R(math.pi, (1, 0, 0)),
       '18_panel_blank': R(math.radians(-90), (1, 0, 0))}
out = json.load(open(ROOT/'concept'/'stand'/'meshes.json'))
out = {k: v for k, v in out.items() if not k.startswith('st_')}
for step in sorted(P.glob('*.step')):
    n = step.stem
    if n.startswith('13_'): continue
    v, f = cq.importers.importStep(str(step)).val().tessellate(0.4, 0.6)
    m = trimesh.Trimesh(np.array([(p.x, p.y, p.z) for p in v]), np.array(f))
    m.apply_transform(inv.get(n, R(math.radians(-90), (1, 0, 0)) if n.startswith('14_') else np.eye(4)))
    ref = trimesh.load(A/(n+'.stl'))
    m.apply_translation(ref.bounds[0]-m.bounds[0])
    err = np.abs(ref.bounds-m.bounds).max(); assert err < 0.6, (n, err)
    out['st_'+n] = {'v': np.round(m.vertices, 1).ravel().tolist(), 'f': m.faces.ravel().tolist()}
    print(n, len(m.faces), round(err, 2))
json.dump(out, open(ROOT/'concept'/'stand'/'meshes.json', 'w'), separators=(',', ':'))
print((ROOT/'concept'/'stand'/'meshes.json').stat().st_size/1e6, 'MB')
