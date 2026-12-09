# Design rules (every part must follow these)

## Honesty
- Never invent a measurement. If a dimension is assumed, mark it as assumed in the CAD source and the docs.
- Never claim that a fit, strength or collision check passed unless it was actually run. Label hand calculations as hand calculations. No FEA has been done.
- Ask the owner for a physical measurement only when the design really depends on it.

## Look
- Apple-inspired: generous radii and soft edges everywhere, with no sharp outside corners.
- Every visible assembly should read as **one coherent piece**. Avoid joints that look glued on, blobs at feet, or members with mismatched cross-sections meeting each other.
- Metallic silver PETG for all printed parts. No RGB or lighting of any kind.
- Shelves and walls use perforations made of whole round holes only (no clipped partial holes at the edges).

## Printing
- **No visible face may be printed against the build plate.** The owner dislikes the squashed first-layer look. Orient every STL and 3MF so the plate side, and any support marks, land on hidden faces:
  - Base: underside down (where the feet go).
  - Pillar: printed standing up, so its bottom end is hidden against the base.
  - Tray: ribbed underside down.
  - Shelves: floor underside down.
  - Handle: the plate side goes toward the inside or underside.
  - If a part can't avoid a visible face down, flag it in the build notes. Never hide it.
- Each part must fit the H2C nozzle it is assigned to, with brim margin. See printing.md.

## Fasteners and assembly
- **Every bolt tightens from one side you can reach** with a normal hex key or nut driver. Never ask the builder to hold a nut in a place they can't see or reach.
- **All nuts are captive**, pressed into hex pockets. Pocket sizes are in fasteners.md.
- **Visible screw heads sit flush** in recesses sized as head height + washer + 0.2 mm.
- **Plastic in compression, steel in tension, screws locate and don't hang loads.**
  - Shelves rest on gussets or ledges.
  - Bolts only stop parts from tipping or lifting.
  - Long-term clamped loads go through steel (the tie rods), not through PETG threads.
- Write the assembly order so no fastener is ever hidden behind a part that's already fitted.
- Use M3, M4 and M5 only. These were tested on the coupon.

## Layout constraints
- Everything below the tray stays inside the tray's footprint. Nothing sticks out the back.
- The back of the pillar stays open for cable routing.
- The mains AC cord stays separate from the low-voltage control wiring, with strain relief. No modifications to anything on mains voltage.
- Keep loaded PETG away from hot exhaust. As a provisional design criterion (not a certified limit), aim to keep loaded PETG below about 40 °C.
