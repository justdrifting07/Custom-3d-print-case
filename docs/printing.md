# Printing

## Printer: Bambu Lab H2C (dual nozzle), using Bambu Studio on Linux
- Left nozzle build volume: 325 × 320 × 320 mm.
- Right nozzle build volume: 325 × 320 × 325 mm.
- Source: the Bambu Lab wiki. Check against the current wiki before you plan plates.
- Parts wider than about 315 mm (allowing for a brim) must be split or turned diagonally. Tray R2 is 312 × 284, so it prints in one piece. The 332 mm handle grip is pre-rotated 30° in its STL to fit.

## Filament: TINMORRY metallic silver PETG
- Manufacturer range: nozzle 230–260 °C, bed 70–90 °C, up to 300 mm/s.
- Drying: 65 °C for 8–12 h. The owner's spool arrived fully sealed.
- What has worked so far: Bambu Studio's **Generic PETG** profile at **Normal** speed printed the fit gauge and the fastener coupon cleanly.
- Use a low-speed process preset for the tray and subsequent case plates. Favor a consistent outer-wall speed on visible silver surfaces, including the rolled-ribbon handle. Use a small curved sample to select the finish before saving the exact speeds in the production 3MF.

## Orientation
See design-rules.md. No visible face may go against the build plate.

## Deliverable format (still to produce)
- One STL and one STEP per part, named `NN_partname`.
- 3MF plates for Bambu Studio with each part already oriented, with nozzle assignment and per-plate notes.
- A note per plate with estimated time and mass, taken from the slicer. Don't guess these numbers.
