# Tray R2 + handle: load analysis (2026-12-10)

This document asks one question: will print set 1 (the tray and the rolled-ribbon handle) hold up for its whole life, first on the desk and later docked on the pedestal at 15°? Everything below is computed. Nothing has been load-tested yet; the physical checks are listed at the end.

Script: `engineering/analysis/tray_fea.py`. Raw results: `engineering/analysis/tray_fea_results.json`.

## Loads used

| Item | Mass | Source | How it is applied |
|---|---|---|---|
| RTX 3080 FE | 1.355 kg | NVIDIA spec (Tom's Hardware table) | Half goes through the 4 board mounts around the slot, half through the PCI post |
| Hyper 612 APEX | 1.129 kg | Reviewed weight (hwbusters) | Through the 4 board mounts around the socket |
| Board + RAM + M.2 | 1.2 kg | **Assumed** | Spread over the 9 mounts |
| Handle | 0.40 kg | **Assumed** (CAD volume 0.39 L, which would be 0.5 kg solid; it prints lighter than that) | On the 6 side bolts |
| Tray | 0.453 kg | Slicer estimate for R1 | Self weight |

Gravity points straight down on the desk. When docked it is tilted 15° (downhill component sin 15°). Total weight is about 45 N, roughly 4.5 kg.

PETG stiffness is an effective printed value. The model uses **1200 MPa** short-term and **400 MPa** for "sustained for years" (creep), both **assumed**, not taken from a TINMORRY datasheet. Both are on the low side for PETG, which makes the deflections conservative.

## Results

Stresses are von Mises. "p99" is the 99th percentile, which is the representative peak. "max" is the single highest element, which always sits right at a point support or bolt and depends on the mesh size, so treat it as an upper bound.

| Case | Max deflection | Stress p99 / max (MPa) |
|---|---|---|
| On the desk, flat | 0.00 mm | 0.02 / 0.08 |
| On the desk + 100 N push on a front corner | 0.01 mm | 0.05 / 0.96 |
| Docked on the 4 original dock points, short term | 1.18 mm (rear-right corner) | 0.49 / 1.39 |
| Docked on the 4 points, **after years (creep)** | **3.53 mm** | 0.49 / 1.39 |
| Docked on the 4 points, 2× bump load | 2.35 mm | 0.99 / 2.79 |
| Docked on the 4 points + 100 N push on the front-right corner | **14.4 mm** | 5.1 / 13.2 |
| **Docked on 4 points + 2 outriggers**, short term | 0.15 mm | 0.19 / 0.65 |
| **4 + 2 outriggers, after years** | **0.46 mm** | 0.19 / 0.65 |
| **4 + 2 outriggers + 100 N corner push** | 1.48 mm | 1.9 / 8.4 (at a bolt) |

## What this means

1. **Desk use (the first build) is a non-issue.** The tray lies flat on its full underside, so stresses are tiny.
2. **Docked on only the original 4 points, the GPU end is a 168 mm cantilever.** It would sag about 3.5 mm over the years, and it would bend about 14 mm if someone leaned on that corner. That is not acceptable for a part that holds a motherboard.
3. **Fix, now in R2:** two more dock-style M4 points ("outriggers") at x = +142, y = −67 and +60, under the GPU end. Supported at all 6 points, long-term sag drops to about 0.5 mm and a 100 N lean to about 1.5 mm. **The pedestal must bolt to all 6 points.** Treat that as a hard requirement for the pedestal design, for example by bringing an arm or the PSU-shelf wall up under the outriggers.
4. **Stress is low everywhere.** Sustained stress is under 0.5 MPa. The provisional sustained-stress limit for printed PETG at room temperature is about 5 MPa (an assumed rule of thumb, not datasheet data). Short-term peaks at the bolts stay well under PETG's tensile strength of roughly 45–50 MPa in typical datasheets, even after allowing for the weaker bond between layers.

## Hand checks (simple calculations, not simulation)

- **Board mounts:** board weight pushes the standoffs down onto the deck, so it is compression. The captive M3 nut only holds preload.
- **Dock bolts, worst case (100 N push, 6 points):** about 150 N on one M4 at most. Nut bearing area is about 30 mm², giving about 5 MPa for a moment. That is fine. The nut pockets sit on 10 mm of deck.
- **Handle, if someone lifts the bench tray by it** (about 4.5 kg, doubled for a jerk = 89 N, 45 N per side):
  - Glue joint: about 830 mm² per side, so about 0.05 MPa. Plastic-bonding epoxies are rated far higher.
  - Upright: about 300 mm², so about 0.15 MPa pulling across the layer lines.
  - Bolts: 3 × M4 per side, about 15 N shear each.

  By hand calculation the handle can carry the bench tray on its own, but this is **untested**. It is still not for carrying the finished PC, whose dock joint is not designed for that.
- **Heat:** PETG softens at about 75–80 °C (glass transition). The project's target for loaded plastic is **under 40 °C**. Hot spots are the deck under the VRM and the PCI post next to the GPU. Measure them (see below).

## Model limits

- Voxel mesh of 3 × 3 × 2 mm. Fillets and small holes are smeared out. Peak stresses next to bolts depend on the mesh.
- The PETG is treated as one uniform material with assumed stiffness. Real prints are weaker across layers.
- The board's own stiffness is ignored. In reality the PCB stiffens the tray, so the real deflections should be smaller.
- Supports are idealised: bolt seats are fixed, and no friction or saddle bearing is modelled. In reality the saddle adds support, which helps.
- The handle bond is not modelled, and neither is impact (dropping a tool on it, knocking it off the desk).

## Physical checks to do (in order)

1. **Fit:** before printing the full tray, print a 60 × 60 mm corner sample around one board mount and one handle bolt. Check the nut press-fit, standoff thread-in and the M4 × 20 reach.
2. **First full tray:** fit the bare board. All 9 standoffs should line up with no forcing.
3. **Heat:** after an hour of gaming, measure the deck under the VRM and the PCI post with a probe or IR thermometer. Over 40 °C means adding a vent or spacer before docking.
4. **Docking (later):** with 6 bolts in, put a dial gauge or a ruler with a fixed reference on the front-right corner. Measure on day 1, day 7 and day 30. If the sag keeps growing past about 1 mm, add support.
