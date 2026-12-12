"""Motherboard tray R4 = R2 mirrored left-right to match the real board (see MIRROR_X).

Motherboard tray R2 (from ChatGPT's R1). Millimetres, +Y forward, deck bottom z=0, top z=14.
Output solids are in print orientation (deck: underside on the plate).

R2 changes vs R1:
- Board mounts asserted against the fit-gauge pattern (9 holes, historical (3.1,0) omitted).
- Removed R1's vertical 'future side rail' holes at x=+/-150 (replaced below).
- Handle joint frozen: 3 horizontal M4 per side through the ribbon side rail into
  captive nuts in slots that open on the hidden underside.
- Outrigger points: 2 more dock-style M4 points at x=+142, y=-67/+60 for a support arm under
  the GPU end (cuts long-term sag of the docked tray, see engineering/analysis).
- Dock joint frozen: R1's four M4 dock holes kept; each gets a 10 mm x 2.5 mm underside
  counterbore that takes a matching spigot on the pedestal dock (locates + carries the
  15-degree downhill shear in bearing instead of through the bolts).
"""
from pathlib import Path
import math
import sys
import cadquery as cq

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]/'print'/'01_tray'
OUT.mkdir(parents=True, exist_ok=True)

def rect(x, y, width, depth, bottom, height, radius=0):
    obj = cq.Workplane("XY").box(width, depth, height, centered=(True, True, False))
    if radius:
        obj = obj.edges("|Z").fillet(radius)
    return obj.translate((x, y, bottom))

def bore(x, y, diameter, bottom, height):
    return cq.Workplane("XY").center(x,y).circle(diameter/2).extrude(height).translate((0,0,bottom))

def hexagon(x,y,af,z,h):
    return cq.Workplane("XY").center(x,y).polygon(6,af/math.cos(math.pi/6)).extrude(h).translate((0,0,z))

# MIRROR FIX (2026-12-12): every coordinate in this file uses the old frame, which had the board
# mirrored (CPU end at -X). Real ATX boards seen from above with the rear I/O edge at -Y have the
# CPU end at +X; the owner's R1 print only fitted the board upside down. All parts are mirrored
# (x -> -x) on export, so the printed parts match the real board. Asserts below stay in the old frame.
MIRROR_X = True

def save(name, part):
    if MIRROR_X:
        part = part.mirror('YZ')
    solid = part.val()
    assert len(part.solids().vals()) == 1 and solid.isValid(), name
    cq.exporters.export(part, str(OUT/(name+'.step')))
    cq.exporters.export(part, str(OUT/(name+'.stl')), tolerance=.035, angularTolerance=.09)
    return solid

# Wide flat bottom lands double as integral desk feet. Through-windows leave
# continuous full-height webs and avoid a broad horizontal skin over empty air.
deck = rect(0,-13,312,284,0,14,10).edges(">Z").fillet(1.5)
for x0,x1,y0,y1 in [
    (-121,-24,-60,53), (-121,-24,-103,-74), (-121,-24,68,104),
    (2,56,-103,-64), (2,56,-46,32), (2,56,55,103),
    (72,133,-78,-11), (72,133,5,101),
]:
    deck=deck.cut(rect((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,-1,16,6))
# Relief below PCI metal bracket toes. Wide enough to allow adjustment about slot 2.
deck=deck.cut(rect(37,-122,79,13,-1,16,2))
pattern=[(0,0),(4.9,0),(11.1,.9),(0,6.1),(4.9,6.1),(11.1,6.1),(0,8.95),(4.9,8.95),(11.1,8.95)]
mounts=[(-152.4+(.65+x)*25.4,-121.92+(.4+y)*25.4) for x,y in pattern]
GAUGE=[(-135.89,-111.76),(-11.43,-111.76),(146.05,-88.9),(-135.89,43.18),(-11.43,43.18),(146.05,43.18),(-135.89,115.57),(-11.43,115.57),(146.05,115.57)]
assert all(abs(a-c)<1e-6 and abs(b-d)<1e-6 for (a,b),(c,d) in zip(mounts,GAUGE)), 'board holes differ from fit gauge'
for x,y in mounts:
    # 3.2 mm roof + measured 2.2 mm nut fits a 6 mm male stud.
    deck=deck.cut(bore(x,y,3.4,-1,16)).cut(hexagon(x,y,5.8,-1,11.8))
# Flush top-loading nut pockets for underside adapters, accessible before board fit.
# Rectangular pairs for future keyed side rails and common pedestal adapter.
DOCK=[(x,y) for x in (-128,-12) for y in (-67,60)]          # frozen: pedestal must match
# R2: two outrigger points on the GPU side (same nut/spigot detail). The pedestal's right-hand
# support arm bolts here so the GPU end is not a 168 mm cantilever carried by plastic for years.
OUTRIGGER=[(142,-67),(142,60)]
for x,y in DOCK+OUTRIGGER:
    deck=deck.cut(bore(x,y,4.5,-1,16)).cut(hexagon(x,y,7.3,10.5,4.5)).cut(bore(x,y,10,-1,3.5))
# Handle side rails: horizontal M4 at z=7 from the outside face into captive nuts.
HANDLE_Y=(-118,0,98); HANDLE_Z=7
for sx in (-1,1):
    for y in HANDLE_Y:
        b=cq.Workplane('YZ').center(y,HANDLE_Z).circle(2.25).extrude(16).translate((sx*156-(16 if sx>0 else 0),0,0))
        deck=deck.cut(b)
        # nut slot: 3.0 wide in X (nut 2.7), 7.3 across flats in Y, open to the underside
        deck=deck.cut(rect(sx*148.5,y,3.0,7.3,-1,1+HANDLE_Z+4.3,0))
# Two vertical screws retain the adjustable PCI bracket tower. Captive nuts below.
for x in (85,100):
    deck=deck.cut(bore(x,-140,4.5,-1,16)).cut(hexagon(x,-140,7.3,-1,5.7))
# keep-out check: every handle nut slot / dock counterbore at least 2 mm from every board-mount nut pocket
for hx,hy in [(sx*148.5,y) for sx in (-1,1) for y in HANDLE_Y]:
    for mx,my in mounts:
        assert abs(hx-mx)>1.5+2.9+2 or abs(hy-my)>3.65+2.9+2, ('handle slot clashes with board mount',hx,hy)
for ox,oy in OUTRIGGER:
    for mx,my in mounts:
        assert math.hypot(ox-mx,oy-my) > 5+4.2+2, ('outrigger clashes with board mount',ox,oy)
save('01_bench_tray',deck)

# Rear I/O retention tower, independent of future shelf GPU mount. Geometry
# relative to tray top. The slotted foot permits +/- 5 mm fore-aft travel.
tower=rect(92.5,-140,29,28,0,6,2).union(rect(92.5,-151,29,6,0,135,1.5))
for x in (85,100):
    tower=tower.cut(rect(x,-139,4.5,14,-1,8,2.2))
    # Open slot in upper tower. Rear-loading hex slide retains the M4 nut.
    tower=tower.cut(rect(x,-151,4.5,10,99,33))
    tower=tower.cut(rect(x,-153,7.3,4,98,35))
# Lay outer side down. Flat hidden contact is the side of the functional tower.
tower=tower.rotate((0,0,0),(0,1,0),90).translate((0,0,107))
save('02_pci_post',tower)
# Sliding shelf with downturned mounting flange. Assembled shelf top is 7 mm
# above the tower screw axes. Flat top faces the card flange in use.
lip=rect(52,-141,110,14,0,5,2).union(rect(92.5,-146,29,4,-10,12,1))
for x in (85,100):
    cut=cq.Workplane('XZ').center(x,-5).circle(2.25).extrude(12,both=True).translate((0,-146,0))
    lip=lip.cut(cut)
lip=lip.cut(rect(35,-140,69,3.4,-1,8,1.65))
# Nut slides across X in an underside channel, flat-to-flat across Y.
lip=lip.cut(rect(35,-140,72,5.8,-1,3.4,1))
lip=lip.rotate((0,0,0),(1,0,0),180).translate((0,0,5))
save('03_pci_retainer',lip)
