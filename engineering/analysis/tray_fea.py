"""Voxel finite-element check of motherboard tray R2 (linear elastic, small strain).

Run:  python engineering/analysis/tray_fea.py [case numbers...]   (needs trimesh, rtree, scikit-fem, pyamg, scipy)
Each case writes engineering/analysis/results/case_N.json; with no arguments all cases run and
engineering/analysis/tray_fea_results.json is (re)built from every case file present.
Several processes can run different case numbers in parallel (about 12-15 min per case on one core).

Model limits (read before trusting numbers):
- Voxels 3 x 3 x 2 mm (trilinear hexes). Fillets and small holes are smeared; stresses next to
  supports and point loads are mesh-dependent, so the 99th-percentile stress is reported as the
  representative peak and the raw max is listed separately.
- Printed PETG treated as homogeneous and isotropic with an EFFECTIVE modulus (walls + 30% gyroid);
  real parts are weaker across layers. Long-term creep is represented by a reduced modulus.
- Masses: RTX 3080 FE 1.355 kg (NVIDIA spec), Hyper 612 APEX 1.129 kg (reviewed weight); board+RAM 1.2 kg
  and handle 0.40 kg are ASSUMPTIONS. Tray self-weight from the slicer estimate (0.453 kg).
"""
import json, math, pathlib, numpy as np, trimesh
from skfem import MeshHex, Basis, ElementHex1, ElementVector, asm, condense, solve
from skfem.models.elasticity import linear_elasticity, lame_parameters
from scipy.sparse.linalg import cg
import pyamg

ROOT = pathlib.Path(__file__).resolve().parents[2]
tray = trimesh.load(ROOT / 'print/01_tray/01_bench_tray.stl')
tray.apply_transform(np.diag([-1.0, 1, 1, 1]))   # exported parts are mirrored; analyse in the old frame
if tray.volume < 0: tray.invert()
G = 9.81
E_SHORT, E_LONG, NU = 1200.0, 400.0, 0.38          # MPa, effective printed values (assumed)

# ---------------- voxel mesh
dx, dz = 3.0, 2.0
xs = np.arange(-156, 156 + 1e-6, dx); ys = np.arange(-155, 129 + 1e-6, dx); zs = np.arange(0, 14 + 1e-6, dz)
m = MeshHex.init_tensor(xs, ys, zs)
cent = m.p[:, m.t].mean(axis=1).T
inside = tray.contains(cent)
m = m.remove_elements(np.nonzero(~inside)[0])
# drop orphan nodes
used = np.unique(m.t); remap = -np.ones(m.p.shape[1], int); remap[used] = np.arange(used.size)
m = MeshHex(m.p[:, used], remap[m.t])
e = ElementVector(ElementHex1()); ib = Basis(m, e, intorder=2)
P = m.p
print('elements', m.t.shape[1], 'dofs', ib.N)

mounts = [(-135.89,-111.76),(-11.43,-111.76),(146.05,-88.9),(-135.89,43.18),(-11.43,43.18),(146.05,43.18),(-135.89,115.57),(-11.43,115.57),(146.05,115.57)]
dock = [(x, y) for x in (-128, -12) for y in (-67, 60)]
outrigger = [(142, -67), (142, 60)]
handle = [(sx*156, y) for sx in (-1, 1) for y in (-118, 0, 98)]

def near(x, y, r, zsel):
    d = np.hypot(P[0]-x, P[1]-y)
    return np.nonzero((d <= r) & zsel)[0]

top = np.isclose(P[2], 14); bot = np.isclose(P[2], 0)

def nodal_force(nodes, F):
    """Spread force vector F (N, tray frame) equally over nodes."""
    f = np.zeros(ib.N)
    for k in range(3):
        f[ib.nodal_dofs[k, nodes]] += F[k] / len(nodes)
    return f

def gravity_dir(tilted):
    # tray rotated -15 deg about X in the pedestal; gravity expressed in the tray frame
    a = math.radians(15) if tilted else 0.0
    return np.array([0.0, -math.sin(a), -math.cos(a)])

def build_loads(tilted, factor=1.0, push=0.0):
    g = gravity_dir(tilted); f = np.zeros(ib.N)
    w_board = 1.2*G; w_cool = 1.129*G; w_gpu = 1.355*G; w_handle = 0.40*G; w_tray = 0.453*G
    for (x, y) in mounts:                                   # board + RAM spread over 9 standoffs
        f += nodal_force(near(x, y, 4.5, top), g*w_board/9)
    for (x, y) in [mounts[0], mounts[1], mounts[3], mounts[4]]:   # cooler via the 4 standoffs around the socket
        f += nodal_force(near(x, y, 4.5, top), g*w_cool/4)
    for (x, y) in [mounts[1], mounts[2], mounts[4], mounts[5]]:   # half of GPU through the slot region
        f += nodal_force(near(x, y, 4.5, top), g*w_gpu/2/4)
    f += nodal_force(np.concatenate([near(85, -140, 5, top), near(100, -140, 5, top)]), g*w_gpu/2)  # other half via bracket post
    for (x, y) in handle:                                   # cosmetic handle on the side rails
        sel = np.nonzero((np.abs(np.abs(P[0])-156) < 1e-6) & (np.abs(P[1]-y) < 6))[0]
        f += nodal_force(sel, g*w_handle/len(handle))
    nodes_all = np.arange(P.shape[1])                       # self weight, spread over all nodes
    f += nodal_force(nodes_all, g*w_tray)
    f *= factor
    if push:                                                # someone leaning on the front-right corner
        sel = np.nonzero(top & (P[0] > 140) & (P[1] > 113))[0]
        f += nodal_force(sel, np.array([0, 0, -push]))
    return f

def supports(case):
    if case == 'desk':      # flat underside lands resting on a desk (vertical restraint only) + pin to stop rigid motion
        n = np.nonzero(bot)[0]
        D = [ib.nodal_dofs[2, n]]
        k = n[np.argmin(np.hypot(P[0, n], P[1, n]))]
        D += [ib.nodal_dofs[0, [k]], ib.nodal_dofs[1, [k]]]
        k2 = n[np.argmax(P[0, n])]; D += [ib.nodal_dofs[1, [k2]]]
        return np.concatenate(D)
    # docked: only the 10 mm spigot seats + bolt clamp area carry the tray (conservative: no saddle bearing)
    pts = dock + (outrigger if case == 'docked6' else [])
    n = np.concatenate([near(x, y, 7.0, bot) for x, y in pts])
    return ib.nodal_dofs[:, n].ravel()

def run(case, E, tilted, factor=1.0, push=0.0):
    lam, mu = lame_parameters(E, NU)
    K = asm(linear_elasticity(lam, mu), ib)
    f = build_loads(tilted, factor, push)
    D = supports(case)
    A, b, x0, I = condense(K, f, D=D)
    ml = pyamg.smoothed_aggregation_solver(A, B=None)
    u_I, info = cg(A, b, rtol=1e-9, maxiter=4000, M=ml.aspreconditioner())
    assert info == 0, info
    u = np.zeros(ib.N); u[I] = u_I
    uz = u[ib.nodal_dofs[2]]
    # element von Mises at centre
    dofs = ib.element_dofs                      # (24, nelem)
    ue = u[dofs]
    # trilinear B at element centre on a regular box
    sig = []
    hx, hy, hz = dx, dx, dz
    loc = m.p[:, m.t]                           # (3, 8, ne)
    xmin = loc.min(axis=1); xmax = loc.max(axis=1)
    ne = m.t.shape[1]
    # derivative of trilinear shapes at centre: dN/dx = +-1/(4 hx) etc. computed from local node positions
    sx = np.sign(loc[0] - (xmin[0]+xmax[0])/2)
    sy = np.sign(loc[1] - (xmin[1]+xmax[1])/2)
    sz = np.sign(loc[2] - (xmin[2]+xmax[2])/2)
    dNx, dNy, dNz = sx/(4*hx), sy/(4*hy), sz/(4*hz)
    ux = ue[0::3]; uy = ue[1::3]; uzz = ue[2::3]       # ElementVector interleaves components per node
    exx = (dNx*ux).sum(0); eyy = (dNy*uy).sum(0); ezz = (dNz*uzz).sum(0)
    gxy = (dNy*ux + dNx*uy).sum(0); gxz = (dNz*ux + dNx*uzz).sum(0); gyz = (dNz*uy + dNy*uzz).sum(0)
    tr = exx+eyy+ezz
    s = [lam*tr+2*mu*exx, lam*tr+2*mu*eyy, lam*tr+2*mu*ezz, mu*gxy, mu*gxz, mu*gyz]
    vm = np.sqrt(0.5*((s[0]-s[1])**2+(s[1]-s[2])**2+(s[2]-s[0])**2)+3*(s[3]**2+s[4]**2+s[5]**2))
    cen = loc.mean(axis=1)
    i99 = np.percentile(vm, 99)
    imax = int(np.argmax(vm))
    return dict(case=case, E_MPa=E, tilted=tilted, factor=factor, push_N=push,
                max_deflection_mm=float(-uz.min()), max_up_mm=float(uz.max()),
                worst_point=[float(v) for v in P[:, int(np.argmin(uz))]],
                vm_p99_MPa=float(i99), vm_max_MPa=float(vm[imax]), vm_max_at=[float(v) for v in cen[:, imax]],
                total_load_N=float(-build_loads(tilted, factor, push)[ib.nodal_dofs[2]].sum()))

if __name__ == '__main__':
    # sanity check of component ordering in ElementVector dofs
    assert np.all(ib.element_dofs[0] == ib.nodal_dofs[0][m.t[0]]), 'dof ordering assumption broken'
    cases = [
        ('desk', E_SHORT, False, 1.0, 0.0, 'On the desk, flat, short term'),
        ('docked', E_SHORT, True, 1.0, 0.0, 'Docked on 4 spigots, 15 deg tilt, short term'),
        ('docked', E_LONG, True, 1.0, 0.0, 'Docked, sustained for years (creep modulus)'),
        ('docked', E_SHORT, True, 2.0, 0.0, 'Docked, 2x dynamic (bumps, moving the case)'),
        ('docked', E_SHORT, True, 1.0, 100.0, 'Docked + 100 N hand push on front-right corner'),
        ('desk', E_SHORT, False, 1.0, 100.0, 'On desk + 100 N hand push on front-right corner'),
        ('docked6', E_SHORT, True, 1.0, 0.0, 'Docked on 4 spigots + 2 outriggers, short term'),
        ('docked6', E_LONG, True, 1.0, 0.0, 'Docked + outriggers, sustained for years'),
        ('docked6', E_SHORT, True, 1.0, 100.0, 'Docked + outriggers + 100 N corner push'),
    ]
    import sys
    pick = [int(a) for a in sys.argv[1:]] or range(len(cases))
    rdir = ROOT/'engineering/analysis/results'; rdir.mkdir(exist_ok=True)
    for i in pick:
        c, E, t, fac, push, label = cases[i]
        r = run(c, E, t, fac, push); r['label'] = label; r['n'] = i
        (rdir/f'case_{i}.json').write_text(json.dumps(r, indent=1))
        print(f"{i} {label:52s} defl {r['max_deflection_mm']:6.2f} mm  vm p99 {r['vm_p99_MPa']:5.2f}  max {r['vm_max_MPa']:5.2f} MPa  load {r['total_load_N']:.0f} N", flush=True)
    if not sys.argv[1:]:
        out = [json.loads((rdir/f'case_{i}.json').read_text()) for i in range(len(cases)) if (rdir/f'case_{i}.json').exists()]
        (ROOT/'engineering/analysis/tray_fea_results.json').write_text(json.dumps(out, indent=1))
