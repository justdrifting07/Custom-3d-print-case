"""Fit sample: the rear-right corner of tray R2 plus a matching piece of the right handle rail.
Checks (before the 22 h tray): M3 nut press-in + standoff thread-in (board mount 146.05,-88.9),
M4 nut in the handle slot + M4x20 reach through the rail (y=-118), M4 nuts + M4x20 for the
PCI post holes (85/100,-140), and the PCI bracket relief edge. Cut straight from the real STEP
files, so it is exactly what the full prints will have.
"""
from pathlib import Path
import cadquery as cq
R = Path(__file__).resolve().parents[2]
OUT = R/'print'/'00_test'; OUT.mkdir(parents=True, exist_ok=True)
tray = cq.importers.importStep(str(R/'print/01_tray/01_bench_tray.step'))
side = cq.importers.importStep(str(R/'print/02_handle/04_handle_side_R.step'))
corner = tray.intersect(cq.Workplane('XY').box(64, 72, 30, centered=(False, False, False)).translate((-156, -155, -1)))   # tray is exported mirrored (x -> -x)
rail = side.intersect(cq.Workplane('XY').box(20, 40, 15, centered=(False, False, False)).translate((155, -138, -0.5)))
for name, wp in (('00_fit_sample_tray_corner', corner), ('00_fit_sample_handle_rail', rail)):
    assert len(wp.solids().vals()) == 1, name
    cq.exporters.export(wp, str(OUT/(name+'.stl')), tolerance=.03, angularTolerance=.08)
    bb = wp.val().BoundingBox(); print(name, round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), round(wp.val().Volume()/1000,1), 'cm3')
