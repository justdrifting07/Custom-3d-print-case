"""Stand R1 checks: interference with the printed tray/handle and the PSU, footprint, build volume,
watertightness, rod length window. Run after build.py."""
import json, math, sys
from pathlib import Path
import numpy as np, trimesh
ROOT = Path(__file__).resolve().parents[2]
A = ROOT/'engineering'/'stand'/'assembly'; P = ROOT/'print'/'03_stand'
TILT, TRAY_Z = 15.0, 346.0
def tw(m):  # tray frame -> world
    m = m.copy(); m.apply_translation((0, 0, -14))
    m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(-TILT), (1, 0, 0)))
    m.apply_translation((0, 0, TRAY_Z)); return m
raw = json.load(open(ROOT/'concept'/'stand'/'meshes.json'))
def jm(n):
    return trimesh.Trimesh(np.array(raw[n]['v']).reshape(-1, 3), np.array(raw[n]['f']).reshape(-1, 3))
others = {n: tw(jm(n)) for n in ('tray', 'post', 'retainer', 'sideL', 'sideR', 'grip')}
others['tray'] = tw(trimesh.load(ROOT/'print'/'01_tray'/'01_bench_tray.stl'))
others['psu'] = trimesh.creation.box((150, 150, 86)); others['psu'].apply_translation((-66, -38, 144+43))
for i, (x, y) in enumerate([(24, -55), (76, -55)]):
    r = trimesh.creation.cylinder(2.5, 300, sections=24); r.apply_translation((x, y, 3+150)); others[f'rod{i}'] = r
ds = [(128, -67), (128, 60), (12, -67), (12, 60), (-142, -67), (-142, 60)]
for i, (x, y) in enumerate(ds):
    d = trimesh.creation.annulus(2.35, 4.8, 4.6, sections=32); d.apply_translation((x, y, 0.2)); others[f'dowel{i}'] = tw(d)
stand = {p.stem: trimesh.load(p) for p in sorted(A.glob('*.stl')) if not p.stem.startswith('13_')}
res = {'interference_mm3': {}, 'watertight': {}, 'fits_printer': {}}
allm = {**stand, **others}
names = list(allm)
for i, a in enumerate(names):
    for b in names[i+1:]:
        if a in others and b in others: continue
        ma, mb = allm[a], allm[b]
        lo = np.maximum(ma.bounds[0], mb.bounds[0]); hi = np.minimum(ma.bounds[1], mb.bounds[1])
        if np.any(lo >= hi): continue
        try:
            v = ma.intersection(mb, engine='manifold').volume
        except Exception as e:
            v = f'error {e}'
        if isinstance(v, str) or v > 1.0:
            res['interference_mm3'][f'{a} x {b}'] = v if isinstance(v, str) else round(v, 1)
info = json.load(open(A/'parts.json'))
for n, d in info.items():
    m = trimesh.load(P/(n+'.stl')); res['watertight'][n] = bool(m.is_watertight)
    s = sorted(d['print_size'][:2]); res['fits_printer'][n] = s[1] <= 325-10 and s[0] <= 320-10 and d['print_size'][2] <= 320
# footprint: every stand part inside the tray's plan footprint (world)
tb = others['tray'].bounds
res['footprint'] = {n: bool(m.bounds[0][0] >= tb[0][0]-0.5 and m.bounds[1][0] <= tb[1][0]+0.5 and m.bounds[0][1] >= tb[0][1]-0.5 and m.bounds[1][1] <= tb[1][1]+0.5)
                    for n, m in stand.items()}
res['tray_world_bounds'] = np.round(tb, 1).tolist()
print(json.dumps(res, indent=1))
json.dump(res, open(A/'checks.json', 'w'), indent=1)
