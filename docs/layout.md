# Layout (concept rev C, 2026-12-09)

These numbers come from `concept/index.html`. They define the look only and have not been engineered or checked for clashes. World frame: the underside of the base is z = 0, and the axes are the same as in measurements.md.

## Pedestal
- **Base:** 300 × 256 × 14 mm, plan corner radius 40. It stays inside the tray footprint. Four rubber feet sit at (±125, ±102).
- **Pillar:**
  - **62 × 140 mm**, spanning x −77 to −15 (left of centre) and y −70 to +70, about 272 mm tall from z 18.
  - U-section open at the back: 10 mm side walls and a 6 mm front wall.
  - Three tie bars cross the open back at z 70, 178 and 262.
  - The control panel is recessed in the front face, centred around z ≈ 215.
- **Left shelves:**
  - Two shelves, cantilevered off the pillar's left face, spanning x −150 to −79 (about 71 mm wide) and 236 mm deep, centred on y −8.
  - Floors at z 70 and z 178. Each has a 46 mm perforated outer wall and rear wall, and an open front.
  - Under each floor, a curved gusset (R26) presses against the pillar.
  - A root flange bolts to the pillar with 2 × M4 into captive nuts inside the pillar.
- **Right lower shelf:** floor at z 40, spanning x −13 to +150. It has a 118 mm tall perforated outer wall and rear wall.
- **PSU shelf:**
  - Floor at z 136, 6 mm thick.
  - The PSU sits on it with its fan facing down over the perforations, centred near x +70, y −38, between z 139 and 225.
  - The PSU fits beside the pillar with about 6 mm to spare.
- **Right outer wall:** this is where the future side-GPU bracket would bolt on, using hidden M4 pockets.

## Tray (tilted 15°, top surface at z ≈ 338 at the pivot)
- The panel is 316 mm wide. The handle style forms the side edges, bringing the overall width to about 340 mm. Depth is 276 to 318 mm depending on the style.
- Two underside ribs run each way. A rounded dock block under the tray sits on top of the pillar, and the tie rods end in it.
- The tray will be printed as left and right halves joined under the motherboard.

## On the tray (tray-local, see measurements.md)
- The board is centred.
- RAM is at the CPU end.
- The cooler sits on the socket. Update its position from the measured socket position (x ≈ −61, y ≈ −1).
- The GPU runs front to back at x ≈ +27 to +35, with its bracket at the rear edge. It overhangs the front of the tray by about 20 mm in the concept, so check this in V10.5.

## Handle (looks-only for now), three candidate styles
- Every style keeps the V10.4 lines: rear legs leaning forward (the leg axis runs y = −88.6 + 0.4·(z − 70.9) in the tray frame), with the top at about z 196–201.
- **Style 1, flat band:** a 14 × 30 mm band, centred on x ±163.2. It runs along the tray side at z −8, rolls up at the rear (R20) into the leg (shifted back 20 mm), and carries on into the crossbar with R40 corners.
- **Style 2, one tube:** a Ø22 mm tube on the same path, closed by a front tube along y = 163.
- **Style 3, solid fins:** 13.6 mm thick fins that form the tray side edges over the full tray length. The leg sits at the V10.4 position, with a concave front sweep. The crossbar matches the fin section.
- At the top, the crossbar should clear the cooler by about 8–16 mm. Re-check this with the measured socket position.
