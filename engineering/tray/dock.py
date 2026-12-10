"""Trial flat mating plate for tray R1; millimetres. No pedestal geometry."""
import cadquery as cq
from pathlib import Path
out=Path('/workspace/output/dock-prototype')
plate=cq.Workplane('XY').box(144,155,8,centered=(True,True,False)).edges('|Z').fillet(6).translate((-70,-3.5,0))
for x in (-128,-12):
 for y in (-67,60):
  plate=plate.cut(cq.Workplane('XY').center(x,y).circle(2.25).extrude(10).translate((0,0,-1)))
  plate=plate.cut(cq.Workplane('XY').center(x,y).circle(5).extrude(4))
assert plate.val().isValid() and len(plate.solids().vals())==1
cq.exporters.export(plate,str(out/'trial_dock_plate.step'))
cq.exporters.export(plate,str(out/'trial_dock_plate.stl'),tolerance=.05)
print('valid',plate.val().isValid(),'volume',plate.val().Volume())
