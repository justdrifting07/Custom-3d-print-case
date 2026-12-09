# Current handoff — 2026-12-09

The owner approved the rolled-ribbon handle shown in [the comparison](img/handle-ideas.png), idea 1, and [the case preview](img/rolled-ribbon-case.png). Use the interactive concept at ../concept/index.html. Keep the 15° tilt, slim front braces, flush connections and flat centered grip.

## Immediate objective

Make a one-piece motherboard tray that can be used on a desk first and transferred to the pedestal with motherboard, cooler and directly slotted RTX 3080 installed. The owner wants to print it in TINMORRY metallic silver PETG at low speed on the H2C. Keep the back of the pillar open for a hand and cable routing. Fasteners must be accessible and visible heads flush. Handle is appearance-only, not approved for lifting.

## Prototype status — do not treat as released

[Tray and dock prototypes](../reference/tray-prototype/) contain STL, STEP and experimental H2C 3MF files. Sources are in ../engineering/tray/. The tray is 312 × 284 × 14 mm. The nine standoff positions follow the printed fit gauge. The M3×6+6 brass standoffs and M3 nuts were selected from the owner's pictured kit. Confirm actual threads and fit.

Bambu Studio 02.09.02.65 CLI reported a manifold tray and an H2C slice inside the plate with a 3 mm brim, 0.4 mm nozzle and textured PEI. Estimated 22 h 6 min and 453 g, 0.2 mm layers, 5 walls, 30% gyroid and 35 mm/s outer wall. The 3MF uses assumed printer/plate settings and must be reviewed and re-sliced locally. No physical fit, thermal, creep, stability or load test has been performed.

The flat trial dock plate is solely a four-hole interface sample. It is not the 15° saddle or an engineered pedestal connection. The tray's four dock holes are at x = -128 and -12, y = -67 and 60 mm. Confirm actual bearing contact, fastener engagement, driver and washer access, and how the installed board transfers to the finished pedestal. The R1 GPU mounting post has exposed screw heads, and its actual position, height, slots, washer clearance and insertion path are unverified. No GPU anti-sag arrangement has been physically checked. The user clarified the RTX 3080 mounts directly to the motherboard. The optional shelf-side GPU bracket is for a possible future second GPU.

The owner specifically asked if the tray will sustain off-center weight and accommodate flush screws, washers and nuts. The answer is not yet established. A prior hand estimate of 8 kg at 90 mm gives 7.1 N·m, but it does not validate the PETG, connection or stability. Design the matching tilted saddle and open-backed pillar, establish load paths and fastener stacks, evaluate creep and stability, and verify using a fit sample and representative sustained loading. Do not claim the prototype is structurally approved.

See [assembly plan](assembly-plan.md), [fastener coupon results](fasteners.md), [board measurements](measurements.md), [printing](printing.md), and [design rules](design-rules.md). The assembly plan is a proposal and still contains older split-tray language. This handoff supersedes conflicting older descriptions. Hardware photos show MYWISH M3/M4/M5/M6 screws in 8/12/16/20 mm lengths and LuKaiSen M3×6+6 and M3×6+#6-32×4 standoffs. The outer diameter of the actual washers is not recorded.
