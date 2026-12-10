# Current instructions

**2026-12-10:** print set 1 (tray R2 + rolled-ribbon handle) is ready; see [CLAUDE-HANDOFF.md](CLAUDE-HANDOFF.md), [../print/README.md](../print/README.md) and [tray-analysis.md](tray-analysis.md). The "Open" list below predates it: the handle choice is settled (rolled ribbon), and the tray is no longer split.

**Read [CLAUDE-HANDOFF.md](CLAUDE-HANDOFF.md) first.** It supersedes outdated status and assembly claims below.

# Handoff: where the case stands (2026-12-09)

First printable release is the standalone populated tray. Its final pedestal must accept it with the motherboard installed. Follow the two-stage sequence in assembly-plan.md.

Owner selected 01 Rolled ribbon. The concept now defaults to this style. Assumed 219 mm local crown height and 42 mm shoulder radius, with the crown midpoint vertically over the tray pivot and braces merging at half height. Appearance model only.

Use [the proposed assembly plan](assembly-plan.md) for the next mechanical revision. It supersedes the rear tie bars and narrow cable opening described in the older concept below.

For the printable rolled-ribbon tray, model the gauge-confirmed motherboard mounts from [measurements.md](measurements.md) using the owned 6 mm standoffs. Omit the unconfirmed historical ATX mounting point. Use [fasteners.md](fasteners.md) for the actual clearance bores, flush head-and-washer recesses and captive nut pockets in the mating parts. Size screw lengths against the assembled stack for full nut engagement and keep each driver accessible from one side. The revised M5 head recess is a design target awaiting a fit check. Apply the tray split, orientation and brim allowance from [printing.md](printing.md) before exporting print files.

Rev E opens on paired front diagonals flowing into a flat transverse lip. The lip depth of 54 mm and thickness of 14 mm are styling assumptions. Appearance review pending. Rev D remains available for comparison as a folded tray with an integral grip. Owner review pending. The 22 mm bend radius, 23 mm crown and 3 mm edge rounds are assumed styling dimensions.

## How the owner wants to work

- **Look first.** He wants quick 3D mockups to settle the look before any verification, plates or heavy engineering. Don't start V10.5+ engineering until he says the look is approved.
- **An interactive, rotatable 3D preview for every revision.** The current one is `concept/index.html`.
- **When he asks a question, give him options.** Offer several options, walk through the reasoning and comparison, then recommend one.
- **Never invent measurements, and never claim a test passed that wasn't run.** Ask for a physical measurement only when it is really needed. Label hand calculations as hand calculations.
- **Don't recommend buying hardware he already owns** (see bom.md).
- **No RGB or lighting.**
- **Apple-style design:** generous curves and rounded corners everywhere. Parts should read as one coherent cast or machined object, never as pieces glued together.

## Decided

1. **Layout** (2026-12-05), detailed in layout.md:
   - A base with one main pillar, set left of centre.
   - Left side: two shelves cantilevered off the pillar, not stacked bins.
   - Right side: a lower shelf, with the PSU on the shelf above it.
   - Everything below the tray stays inside the tray's footprint, with nothing sticking out the back.
   - The motherboard tray sits on top, tilted 15° (G5 style), with the handle above it.
2. **GPU orientation:** the RTX 3080 FE runs front to back (along Y), with its bracket at the rear I/O edge. The V10.4 assembly had it wrong, running along X.
3. **Motherboard hole pattern:** confirmed on the real board with the printed fit gauge (`reference/V10.4/01_ATX_candidate_fit_gauge`). All board holes match the gauge.
4. **Fastener geometry:** confirmed with the printed coupon. See fasteners.md.
5. **Socket and slot positions:** measured. See measurements.md.
6. **Pillar structure** (2026-12-09), detailed in structure.md:
   - 62 × 140 mm, U-section, **open at the back** for cable routing. The owner explicitly wants the back open so he can organise cables.
   - Two M5 steel tie rods run inside the side walls, from the base up into the tray dock.
   - Tie bars cross the open back. They also serve as cable-tie points.
7. **Second GPU:** deferred. The right outer shelf wall gets 4 hidden M4 captive-nut pockets and a cable pass-through, so a side-GPU bracket can bolt on later without reprinting anything. The B850-E's second x16 slot is only PCIe 4.0 x1, so a future second GPU would use an M.2-to-PCIe x4 riser.
8. **The handle is looks-only for now.** The owner said not to worry about it carrying the PC's weight yet. The README in V10.4 also says "never lift by the handle". (Briefly, he chose a load-bearing handle, then reversed that to aesthetics only.)
9. **All shelves and walls are separate bolt-on prints.**

## Open, in this order

1. **Handle style choice (blocking).** Three candidates are in the concept. Switch between them under "Handle style", or see `docs/img/handle_styles_compare.png`:
   - **1, Flat band:** a 14 × 30 mm band forms the tray sides, rolls up at the back into the legs, then runs across as the crossbar.
   - **2, One tube:** a single 22 mm tube in a closed loop around all four tray edges, rising into the handle.
   - **3, Solid fins:** each side is one solid sculpted fin that forms the tray side edge, with a flat crossbar of the same section.

   Four earlier attempts were rejected. See decision-log.md before proposing anything new. If none of the three land, ask for a reference photo.
2. **Overall look sign-off:** shelves, pillar, base, control panel.
3. **V10.5 engineering of the approved look.** Use CadQuery, as V10.4 did. Apply:
   - measurements.md (socket, slot and board positions)
   - fasteners.md (holes, flush recesses, nut pockets)
   - design-rules.md (orientation, one-side tightening, captive nuts)
   - structure.md (tie rods, gussets, joints)
4. **Plate check:**
   - The tray is 316 to 340 mm wide depending on the handle style, which is wider than one H2C nozzle's 325 mm. So the tray will be split into left and right halves joined under the motherboard, where the seam is hidden.
   - Check every part against the build volumes in printing.md, with brim margin.
5. **Control panel:**
   - On the pillar front: orange guarded ARM toggle, silver momentary START, USB-C, USB-A and a 3.5 mm jack. No lighting.
   - The cutouts need the real parts measured, and those parts are not bought yet.
   - Leave room for an optional ESP32 relay wired in parallel with START, as a backup for remote power-on (Wake-on-LAN is the main method).
6. **Deliverables:**
   - STL and STEP per part, plus 3MF plates for Bambu Studio, oriented per the design rules.
   - A BOM with exact screw lengths.
   - Step-by-step assembly instructions, in an order where no fastener ends up hidden behind an already-fitted part.

## What exists today

| Item | Where | Notes |
|---|---|---|
| Look concept, rev C (3 handle styles, open pillar) | `concept/index.html` | three.js. Shapes are approximate, for appearance only. |
| Handle comparison render | `docs/img/handle_styles_compare.png` | |
| Original V10.4 engineering draft | `reference/V10.4/` | Old layout (the PSU hung behind the tray), now superseded. Still useful for its CadQuery patterns, the ATX hole math and the handle sweep. |
| Fit gauge and fastener coupon | `reference/V10.4/01_*`, `02_*` | Both printed and tested. Results are in measurements.md and fasteners.md. |
