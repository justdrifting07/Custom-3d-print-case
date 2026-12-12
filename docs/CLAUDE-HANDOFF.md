# Current handoff — 2026-12-10 (Claude), updated 2026-12-12

> **2026-12-12 frame fix:** the board was mirrored in every earlier file (R1 and R2). The exported tray parts are now mirrored to match the real board: CPU end at +X, GPU slot, PCI post and outriggers at -X. Numbers written below and in the scripts are still in the OLD frame (CPU at -X); `MIRROR_X` flips them on export. Any new pedestal work must use the exported (mirrored) geometry. See decision-log.md.

**Print set 1 is ready to print:** the motherboard tray R2, the PCI post and retainer, and the rolled-ribbon handle (2 sides + grip). Files and the step-by-step build are in [print/README.md](../print/README.md). The load analysis is in [tray-analysis.md](tray-analysis.md). The interactive preview is at `concept/print-set-1/index.html`.

- **Board holes:** the 9 mounts are asserted in `engineering/tray/build.py` against the fit-gauge pattern. Checked on the exported STEP: all 9 bores sit exactly on the gauge holes, and the historical (3.1, 0) hole is left out.
- **Handle:** the owner-approved rolled ribbon, kept exactly to ChatGPT's concept lines (crown, R42 shoulders, lean, slim front diagonal, flat grip). Ribbon thickness went from 6 to 10 mm so the M4 heads can sit flush. Each side is one plate (rail + upright + diagonal). It bolts to the tray with 3 × M4 × 20 into captive nuts, from the outside. The grip is epoxied onto tongues in the side uprights. It is cosmetic, not rated for carrying the PC.
- **Frozen interface for the pedestal:** 6 × M4 dock points. Four are at x −128 / −12, y −67 / +60. Two outriggers are at x +142, y −67 / +60. Each has a Ø10 × 2.5 underside locating seat and a captive nut in a top pocket. **The pedestal must use all 6**: with only 4, the GPU end sags about 3.5 mm over the years (see tray-analysis.md).
- **Not done:** no physical load, heat or creep test yet. The R1 3MF plates in reference/tray-prototype are out of date; re-slice R2 locally.

## Next (pedestal phase)
Design the 15° saddle/dock to the 6-point interface above. Then the open-back pillar per assembly-plan.md, then the shelves and the PSU shelf. Keep the handle untouched.

---

# Earlier handoff — 2026-12-09 (ChatGPT, partly superseded above)

The owner approved the rolled-ribbon handle shown in [the comparison](img/handle-ideas.png), idea 1, and [the case preview](img/rolled-ribbon-case.png). Use the interactive concept at ../concept/index.html. Keep the 15° tilt, slim front braces, flush connections and flat centered grip.

## Immediate objective

Make a one-piece motherboard tray that can be used on a desk first and transferred to the pedestal with motherboard, cooler and directly slotted RTX 3080 installed. The owner wants to print it in TINMORRY metallic silver PETG at low speed on the H2C. Keep the back of the pillar open for a hand and cable routing. Fasteners must be accessible and visible heads flush. Handle is appearance-only, not approved for lifting.

## Prototype status — do not treat as released

[Tray and dock prototypes](../reference/tray-prototype/) contain STL, STEP and experimental H2C 3MF files. Sources are in ../engineering/tray/. The tray is 312 × 284 × 14 mm. The nine standoff positions follow the printed fit gauge. The M3×6+6 brass standoffs and M3 nuts were selected from the owner's pictured kit. Confirm actual threads and fit.

Bambu Studio 02.09.02.65 CLI reported a manifold tray and an H2C slice inside the plate with a 3 mm brim, 0.4 mm nozzle and textured PEI. Estimated 22 h 6 min and 453 g, 0.2 mm layers, 5 walls, 30% gyroid and 35 mm/s outer wall. The 3MF uses assumed printer/plate settings and must be reviewed and re-sliced locally. No physical fit, thermal, creep, stability or load test has been performed.

The flat trial dock plate is solely a four-hole interface sample. It is not the 15° saddle or an engineered pedestal connection. The tray's four dock holes are at x = -128 and -12, y = -67 and 60 mm. Confirm actual bearing contact, fastener engagement, driver and washer access, and how the installed board transfers to the finished pedestal. The R1 GPU mounting post has exposed screw heads, and its actual position, height, slots, washer clearance and insertion path are unverified. No GPU anti-sag arrangement has been physically checked. The user clarified the RTX 3080 mounts directly to the motherboard. The optional shelf-side GPU bracket is for a possible future second GPU.

The owner specifically asked if the tray will sustain off-center weight and accommodate flush screws, washers and nuts. The answer is not yet established. A prior hand estimate of 8 kg at 90 mm gives 7.1 N·m, but it does not validate the PETG, connection or stability. Design the matching tilted saddle and open-backed pillar, establish load paths and fastener stacks, evaluate creep and stability, and verify using a fit sample and representative sustained loading. Do not claim the prototype is structurally approved.

See [assembly plan](assembly-plan.md), [fastener coupon results](fasteners.md), [board measurements](measurements.md), [printing](printing.md), and [design rules](design-rules.md). The assembly plan is a proposal and still contains older split-tray language. This handoff supersedes conflicting older descriptions. Hardware photos show MYWISH M3/M4/M5/M6 screws in 8/12/16/20 mm lengths and LuKaiSen M3×6+6 and M3×6+#6-32×4 standoffs. The outer diameter of the actual washers is not recorded.
