# Structure: pillar, joints and long-term load

The owner asked for the case to "totally handle the downward force and force over time". These are **hand calculations with assumed loads**: no FEA and no physical tests.

## Assumed design loads (deliberately generous)
- Tray assembly (board, GPU, cooler, tray, handle): 8 kg, with its centre of mass 90 mm off the pillar centre.
- Each left shelf: 3 kg, with its centre of mass 40 mm out from the pillar face.
- Whole case if lifted: about 15 kg.

## Results for the 62 × 140 mm section with 4 mm walls (closed-box values)
| Check | Result |
|---|---|
| Compression in the walls | ~0.09 MPa |
| Side-to-side bending (weak axis) | ~0.33 MPa |
| Front-to-back bending | ~0.09 MPa |
| Tension in a shelf root bolt | ~52 N |
| Each M5 rod if the case is lifted (2 rods) | ~5 MPa, against roughly 400 MPa or more for steel |

PETG's strength is in the tens of MPa, so the walls are far from their limit. The real risks are at the joints:
- PETG creeps under a clamped screw, so the screw slowly loses its grip.
- Layers can peel apart when loaded in tension, which matters most if the case is lifted.
- Heat speeds up creep.

The pillar is now a U-section open at the back. That makes it much weaker in twisting than the closed box these numbers assume. The tie bars across the back and the rods inside the side walls are there to recover that. Redo the check for the U-section in V10.5.

## Measures in the concept
1. **Two M5 steel tie rods**, about 310 mm long, run inside the pillar side walls (rod centres about 5 mm in from each side face). They go from nut pockets under the base up into the tray dock.
   - The top nut is captive in the dock. Tighten only from underneath.
   - The rods keep every printed layer clamped in compression and carry any tension.
2. **Pillar printed standing up**, with 10 mm side walls and a 6 mm front wall.
3. **Tie bars across the open back** at the shelf heights and near the top.
4. **Shelves sit on curved gussets** that press against the pillar wall. Two M4 bolts into captive nuts only stop each shelf from tipping.
5. **No load-bearing threads in plastic.** Use captive steel nuts everywhere.

## Balance (rough, using estimated masses)
- The centre of mass sits about 8 mm right of centre, or about 23 mm with a second GPU fitted. The feet are 125 mm out each side, and there's about 100 mm of margin front to back.
- The case has to tilt about 20° before it tips over.
- Heavy items kept low, like the PSU, help stability.

## Handle
The handle is looks-only for now. If it is later made load-bearing, the load path would be: handle → tray → dock → tie rods → base. You'd then need a hidden metal tube (about 30 cm) in the crossbar and a proper joint between the handle and the tray. Until that's done, the handle must not be used for lifting.
