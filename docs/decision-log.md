# Decision log (newest first)

## 2026-12-12
- **Mirror error found (owner's printed R1 tray):** the board only lined up with the tray upside down. The whole design frame had the board mirrored left-right: CPU end at -X when it is really at +X, seen from above with the rear I/O edge at -Y. The fit gauge hid this because a flat gauge can be flipped. Fix: all tray parts are now exported mirrored (`MIRROR_X` in engineering/tray/build.py). Hole sizes and fits are unchanged. The analysis results still hold by symmetry. **New frame: CPU end, socket (x +61) and cooler at +X; x16 slot (x about -27), PCI post (x -85/-100) and the outrigger dock points (x -142) at -X.** The handle is symmetric and unchanged.

## 2026-12-10
- Fit sample passed (owner): the M3 nut and standoff, the PCI M4, and the handle-edge M4 nut slot all fit. The nut stays in the underside slot and the side screw threads through it. Tray R2 holes are confirmed. A brief R3 change, made on a misread of the photo, was reverted.
- Fit sample (owner): the M3 standoff, PCI M4 and nut pockets fit well. The handle-edge M4 jammed about 2 mm short. Cause: the R2 nut slot opened to the underside, so the nut slid off the screw axis, and the 16 mm bore was too short for an M4 × 20 tested without the rail. **Tray R3:** the slot now opens from the top (hidden under the board) so the nut rests on the axis, the slot is 2.9 wide, and the bore is 21 deep.
- Owner: keep ChatGPT's rolled-ribbon handle exactly ("your designs were terrible"), build it into the final design, and print the motherboard tray first so the PC runs on a desk. The pedestal attaches later.
- Tray R2: board holes match the fit gauge, and handle and dock points are frozen. **Added 2 outrigger dock points under the GPU end** after the analysis showed 3.5 mm long-term sag on 4 points (0.5 mm with 6).
- Handle R1: 10 mm ribbon (concept 6) for flush M4 heads. Bolted sides plus an epoxied grip. M4 × 20, not 16, so the bolt passes fully through the nut.
- Tray stays one piece (312 × 284 fits the 325 × 320 plate with a brim), so the earlier split-tray plan is dropped.

Owner wants the motherboard tray first for operating the PC on a desk. Proposed outboard bench feet and side-access dock retainers permit transfer with electronics installed.

Owner selected 01 Rolled ribbon. The concept now defaults to this style. Assumed 219 mm local crown height and 42 mm shoulder radius, with the crown midpoint vertically over the tray pivot and braces merging at half height. Appearance model only.

Rev E adds the requested A-shaped sides and G5-style flat crown. The 54 × 14 mm lip section is provisional.

Rev D proposes folding the tray into the handle to keep the sides flush throughout the bend. Appearance review pending.

## 2026-12-09
- Owner prefers low-speed printing for a more even metallic silver finish on the tray and case.
- Owner requires hand access through the rear of the support. Proposed a forward closed structural section, clear rear cable bay and base-supported outer PSU rail. See assembly-plan.md for print splits and service sequence.
- Owner requested that the printable rolled-ribbon case incorporate the coupon-tested fastener fits and gauge-confirmed board mounts. See the print handoff for the outstanding M5 recess check.
- **The handle went through four attempts, all rejected by the owner.** Don't repeat these:
  1. Load-bearing legs printed into widened tray halves, with flared roots. Owner: "looks even worse".
  2. Two new swept front and rear arches with flared roots. Owner: "ew".
  3. The original V10.4 handle shape with concave cove fillets at the feet. Owner: "ew, looks hot glued on". (The original shape itself was fine. He said "keep the old style, just change the way it connects".)
  4. The V10.4 lines rebuilt as solid side frames (tray rail, leg and arm with a triangular window) forming the tray edges, plus a squircle crossbar. Owner: "liked it better" at first, then "still doesn't look like one coherent piece".
  - Lesson: mixed cross-sections (a round tube meeting flat slabs meeting thin struts) read as an assembly. Use one consistent section and one continuous form.
  - Now offered: three styles (flat band, one tube, solid fins). **Waiting on the owner's pick.**
- **Handle function:** he briefly chose load-bearing, then said to make it looks-only for now.
- **Pillar:** widened from 48 to 62 mm, with M5 tie rods, gussets and captive nuts. A screw-on rear cable cover was tried, then **removed**: the owner wants the back open for cable routing.
- **Second GPU:** deferred. Add hidden M4 pockets now so it can be bolted on later.
- **Rules added:** no visible face on the build plate; every bolt tightened from one reachable side; all nuts captive.
- **Socket and slot measurements finished** (see measurements.md).

## 2026-12-08
- Fastener coupon printed and measured. The M4 4.5 mm hole was chosen over 4.7. The owner wants visible screw heads flush.
- Fit gauge printed. The board holes match the gauge.

## 2026-12-05
- **Layout changed** from V10.4: two left shelves cantilevered off the pillar (not stacked bins), and on the right a lower shelf with the PSU on the shelf above it. Everything stays within the tray footprint.
- **Look first:** mockups only, with no verification until the look is approved.

## 2026-12-04
- Handoff from V10.4. In the V10.4 assembly the GPU ran along X, which is wrong. It should run along Y, with the bracket at the rear.

## 2026-12-14: Stand and shelves look rev D (awaiting approval)
- Tray, PCI post, handle sides and grip printed. Next: stand (dock wedge, pillar, base) and shelves.
- Rev C pedestal flipped left-right with the board-frame fix: pillar now x +15..+77 under the CPU/cooler and the four dock points (x +12/+128); two outrigger rails under the tray reach the GPU-side points at x -142. From the front, the two small shelves are on the owner's left and the PSU unit on the right.
- Dock wedge: flat bottom on the pillar top (z 294), top follows the 15° tray underside.
- Wi-Fi antenna: three candidate spots in the viewer (A rear handle leg on the CPU side, recommended; B on the grip; C lower shelf). Antenna size is a placeholder until measured.
- Viewer: concept/stand/ (artifact bd9847aa-408e-474b-9364-4481af5cf21b). Look only, nothing engineered yet.

## 2026-12-14: Stand and shelves R1 engineered (look rev D approved by the owner)
- Antenna mount dropped: the owner's antenna has a sticky base.
- Rods: owner bought HiPicco M5-0.8 304 stainless rods with nuts (300-305 mm). Stand accepts 300-305 mm: base recess 9 deep, dock nut slot 2 mm above the pillar top, 4 mm stop hole above it.
- Pillar moved to x 19..81 (was 15..77 in the look) so the rod nut slot clears the dock bolt counterbore at x 12. Rods at (24,-55) and (76,-55).
- Dock = wedge + tapered rails (30 -> 14 mm) in one print, contact face on the plate. Spigots replaced by 6 printed dowel rings so the contact face can print flat.
- Rod nuts slide into slots open to the hidden rear face; tightened from under the base with an 8 mm socket.
- Left shelves print standing on their rear wall (the only plate face, back of the case); flange and gusset run to the rear wall so nothing overhangs.
- Panel blank fills a 24 x 116 window in the pillar front until the switches are bought.
- Checks run (engineering/stand/check.py): no clashes with tray/handle/PSU/rods, watertight, fits the H2C, inside the tray footprint, overhang scan. Strength = hand calcs only.
- Files: print/03_stand/ (README has hardware and assembly order). Preview artifact bd9847aa-408e-474b-9364-4481af5cf21b.
