# Print set 3: stand and shelves (R1)

Built by `engineering/stand/build.py`, checked by `engineering/stand/check.py` (results in
`engineering/stand/assembly/checks.json`). Every STL here is already in print orientation.

## What the checks actually covered (run 2026-12-14)
- No overlap between any stand part and the printed tray, PCI post/retainer, handle sides, grip,
  the PSU (150 × 150 × 86 box) or the two M5 rods (mesh boolean, > 1 mm³ counts as a clash).
- Every STL is watertight, fits the H2C (325 × 320 × 320 with 10 mm brim margin), and the whole
  stand stays inside the tray's footprint.
- Overhang scan: nothing steeper than 45° except short bridges (tie bars, nut-slot roofs).
- Not checked: real strength. Loads are hand calculations with assumed masses (below), no FEA.

## Parts
| File | Qty | Print orientation | Notes |
|---|---|---|---|
| 10_base | 1 | underside down | 300 × 256 × 14 |
| 11_pillar | 1 | standing, bottom down | 282 tall. Brim 5 mm, it's tall and narrow |
| 12_dock | 1 | tray-contact face down | wedge grows up, rails lie flat |
| 13_dock_dowel | 6 | flat | tiny rings, print with the dock |
| 14_left_shelf_low / _high | 1 + 1 | **rear wall down** | see note 1 |
| 15_right_walls | 1 | bottom down | L-shaped outer + rear wall |
| 16_right_floor | 1 | underside down | |
| 17_psu_shelf | 1 | underside down | |
| 18_panel_blank | 1 | back down, front face up | |

Note 1: each left shelf prints standing on its rear wall, so every other face prints vertical
with no supports. The one face on the plate is the outside of the rear wall, which faces the back
of the case. If you'd rather keep that face off the plate, it has to print on its pillar side with
supports under the outer wall, and those support marks land on the inside of the shelf.

## Settings (TINMORRY PETG, 0.4 nozzle)
- Structural parts (base, pillar, dock): 0.20 mm layers, 5 walls, 6 top / 5 bottom, 25% gyroid.
- Shelves, walls, floors, panel: same look settings as the handle (0.12–0.16 mm, 4–5 walls, 15% gyroid).
- No supports needed on any part.

## Hardware
| Item | Qty | Where |
|---|---|---|
| M5 threaded rod, 300–305 mm (bought) | 2 | pillar side walls |
| M5 nut + M5 washer | 2 + 2 | captive in the dock (slide in from the back) |
| M5 nut + M5 washer | 2 + 2 | under the base, tightened with an 8 mm socket |
| M4 nut | 6 | in the tray's 6 dock pockets (see step 2) |
| M4 × 20 button head | 6 | dock to tray |
| M4 × 20 button head + M4 nut | 5 + 5 | base up into the right-wall feet |
| M4 × 16 button head + M4 nut | 4 + 4 | left shelves into the pillar |
| M4 × 12 button head + M4 nut | 4 + 4 | PSU shelf into the wall tops |
| M3 × 8 + M3 nut | 2 + 2 | panel blank |
| Stick-on rubber feet, at least 3 mm tall | 4 | under the base corners |

## Assembly order (every bolt is reachable when you get to it)
1. Press the nuts in: 4 × M4 into the pillar's channel-side pockets, 2 × M3 into the front-wall
   pockets beside the window, 5 × M4 into the wall feet slots, 4 × M4 into the wall-top slots.
2. Tray: the 6 dock nut pockets sit under the motherboard. If they're empty, take the board off,
   drop an M4 nut into each, and refit the board.
3. Dock: slide an M5 washer, then an M5 nut, into each slot on the back of the wedge. Put the 6
   dowel rings in the dock's round seats. Lay the tray upside down on a towel, set the dock on it
   (rings into the tray's counterbores) and fit the 6 × M4 × 20 from the dock side.
4. Base + right walls: 5 × M4 × 20 up through the base into the wall feet.
5. Stand the pillar in the base pocket.
6. Lay the right lower shelf on its ledges. Fit the PSU shelf on the walls with 4 × M4 × 12.
7. Hang each left shelf on the pillar with 2 × M4 × 16 from inside the shelf.
8. Set the tray + dock on top of the pillar (the pocket under the wedge locates it). From under
   the base, push each rod up through the base and pillar and screw it into the dock nut until it
   stops, then back it off 2 turns. Add a washer and nut from below and snug them with an 8 mm
   socket. Snug, not cranked: PETG creeps. Re-snug after a week.
9. PSU on its shelf (fan down, mains socket to the back), panel blank in with 2 × M3 × 8 from
   inside the pillar, feet on.

## Hand calculations (assumed loads, not tested)
- Dock rails: about 15 N each at the GPU-side tip (assumed 3 kg on that end). Root stress about
  0.7 MPa. Tip deflection about 0.4 mm short-term, perhaps 1.3 mm after years of creep.
- Left shelf with 3 kg 35 mm out: about 18 N total tension in its two bolts; the gusset carries
  the rest in compression.
- PSU shelf with an assumed 2 kg PSU: about 0.15 mm sag.

## Combined plates (plates/, made by engineering/stand/plates.py)
Four 3MF plates. Every part keeps its print orientation, and parts are at least 4 mm apart (8 mm round the pillar for its brim). Open each one in Bambu Studio. Don't press Arrange, because plate C nests the lower shelf inside the L of the right walls on purpose.
| Plate | Parts | Settings |
|---|---|---|
| A | base + 6 dowel rings | structural (0.20 mm, 5 walls, 25% gyroid) |
| B | dock + pillar (stands 282 tall, 5 mm brim) | structural |
| C | right walls with the lower shelf nested inside, both left shelves, panel blank | look (0.12-0.16 mm) |
| D | PSU shelf | look |
