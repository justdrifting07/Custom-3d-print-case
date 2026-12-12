# Print set 1: motherboard tray + rolled-ribbon handle (2026-12-10, tray mirrored 2026-12-12)

**2026-12-12:** the tray, PCI post and retainer are now mirrored left-right to match the real board. Any tray printed before this date, including the R1 3MF, only fits the board upside down. Reprint it from these files.

These are the parts to print first. With them the PC runs on a desk. The pedestal, shelves and base come later, and they bolt onto points that are already in this tray, so nothing here needs reprinting.

Sources: `engineering/tray/build.py` (tray R2, PCI post, PCI retainer) and `engineering/handle/build.py` (handle R1, the owner-approved "rolled ribbon" from `concept/a-frame-tray.js`). Rebuild with `python engineering/tray/build.py` and `python engineering/handle/build.py`. Every STL is a closed mesh, already in print orientation.

| File | Size (mm) | Print orientation (face on the plate) | Notes |
|---|---|---|---|
| `00_test/00_fit_sample_tray_corner` + `00_fit_sample_handle_rail` | 64 × 72 × 14 and 10 × 40 × 14 | Underside (both) | **Print this first (a short print; check the slicer time).** It is cut straight from the real tray and handle, so it tests the exact holes and pockets. |
| `01_tray/01_bench_tray` | 312 × 284 × 14 | Underside, which is hidden on the desk and on the pedestal | Fits the 325 × 320 plate with a 3 mm brim (about 318 × 290). Print it first. |
| `01_tray/02_pci_post` | 29 × 28 × 135 tall, printed lying down | Its outer side face | Holds the GPU bracket end. |
| `01_tray/03_pci_retainer` | 110 × 14 × 15 | Its top face, which sits against the card bracket and can't be seen | Slides on the post to clamp the GPU bracket. |
| `02_handle/04_handle_side_L`, `_R` | 10 × 266 × 203 tall | Rail underside, which sits flush with the tray underside and is hidden | Tall and thin. Use a brim (5 mm or more) and print both sides on one plate so each one cools between layers. |
| `02_handle/05_handle_grip` | 332 long, so it is pre-rotated 30° to fit (footprint about 297 × 195), 30 tall | Its rear band edge, which faces the cable side at the back | No supports. The two bond slots are closed pockets in the leg ends. |
| `02_handle/_grip_in_tray_frame.stl` | – | – | Assembly reference only. Don't print it. |

ChatGPT's earlier Bambu Studio slice of R1 used 0.2 mm layers, 5 walls, 30% gyroid, a 35 mm/s outer wall, textured PEI and a 3 mm brim, and estimated about 22 h and 453 g for the tray. Use those settings as the starting point, then **re-slice locally**. R2 adds holes and pockets, so the time and mass will differ slightly. The `reference/tray-prototype/*.3mf` plates are R1 and out of date. Keep the 5 walls: the analysis assumes solid-ish walls around every hole.

## Hardware for this set (all from the owned MYWISH and LuKaiSen kits, except the adhesive)

| Where | Qty | Part | Why this length |
|---|---|---|---|
| Board mounts | 9 | M3 × 6 + 6 male-female standoff, plus an M3 nut pressed into each underside hex pocket | The stud passes the 3.2 mm roof and leaves 2.8 mm for the 2.2 mm nut. The standoff threads down from the top into the captive nut. |
| Board to standoffs | 9 | M3 board screws (supplied with the standoffs) | – |
| Handle sides to tray | 6 | M4 × **20** button head + washer, plus an M4 nut in each underside slot | The head and washer sit flush in the 3.9 mm recess. An M4 × 16 would only just reach through the nut, so use 20. Drive it from the outside. |
| PCI post to tray | 2 | M4 × 20 + washer, plus an M4 nut in the underside hex pocket | The tip ends flush with the tray underside or just above it. |
| Retainer to post | 2 | M4 × 12, plus an M4 nut slid into the post's rear slot | – |
| GPU bracket tab | 1 | M3 × 8, plus an M3 nut slid into the retainer's underside channel | – |
| Grip bond | – | 2-part epoxy that bonds PETG, such as a plastic-bonding epoxy | Scuff both faces with 220 grit and wipe with isopropyl alcohol first. Gel CA also works but is more brittle. |
| Dock points (later) | 4 + 2 | M4, bolted up from the pedestal into nuts in the tray's top pockets | Length gets set when the pedestal is designed. Leave these holes empty for now. |

## Assembly order (desk build)

1. Press all the nuts in before anything covers them: 9 × M3 (board pockets, underside), 6 × M4 (handle slots, underside), and 2 × M4 (PCI post pockets, underside). The 6 dock pockets on the top stay empty until the pedestal exists. If a nut is loose, a drop of CA on its pocket wall holds it.
2. Thread the 9 standoffs down into the nuts, finger-tight plus a quarter turn. PETG doesn't like over-torque.
3. Bolt the PCI post on, leaving it loose enough to slide.
4. Bolt both handle sides to the tray with 3 × M4 × 20 each.
5. Dry-fit the grip on the two tongues. It should seat fully without forcing. Then epoxy it **with the sides bolted to the tray**, so the tray holds the alignment. Leave it to cure fully, as the epoxy's label says, before handling.
6. Mount the board, cooler and RAM. Plug the RTX 3080 into the x16 slot, slide the post so the bracket sits against it, lower the retainer onto the bracket tab, and tighten its M4s and the M3 bracket screw. Then tighten the post's two M4s.
7. The PSU sits beside the tray for now, with slack in the cables so they can't tug the tray.

**The handle is cosmetic.** Don't carry the finished PC by it. Its joints probably hold the bench tray on its own (see `docs/tray-analysis.md`), but that hasn't been tested.
