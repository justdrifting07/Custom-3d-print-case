# Fasteners: coupon results and the sizes to design with

The fastener coupon (`reference/V10.4/02_fastener_coupon`) was printed on 2026-12-08 in TINMORRY PETG, using Bambu Studio's Generic PETG profile at Normal speed. The print came out clean.

## Measured hardware (calipers)

| | M3 | M4 | M5 |
|---|---|---|---|
| Button-head height | 2.1 | 2.9 | 4.15 |
| Washer thickness | slightly under the M4 washer | slightly under the M5 washer | just under 1.0 |
| Nut thickness | 2.2 | 2.7 | 3.6 |

All washers are under 1 mm. The nuts are thinner than DIN 934, so design to these measured values.

## Results

| Feature | M3 | M4 | M5 | Verdict |
|---|---|---|---|---|
| Through-hole Ø | 3.4 | **4.5** | 5.5 | Right fit. Needs a slight twist, and the owner says that's perfect. The loose M4 option (4.7) was rejected in favour of 4.5. |
| Hex pocket (across flats) | 5.8 | 7.3 | 8.3 | Confirmed. Nuts press in and stay put. |
| Head recess Ø (coupon) | 6.0 | 7.6 | 9.0 | M3 and M4 are fine. M5 looked tight, so add about 0.5–1 mm. |
| Head recess depth (coupon) | 4 | 4 | 4 | Too shallow for the M5 head plus washer. Use the values below. |

## Values to design with

The owner wants visible screw heads **flush**.

| | M3 | M4 | M5 |
|---|---|---|---|
| Through-hole Ø | 3.4 | 4.5 | 5.5 |
| Head recess Ø | 6.0 | 7.6 | **10.0** |
| Head recess depth = head + washer + 0.2 | **~2.9** | **~3.9** | **~5.3** |
| Hex pocket AF | 5.8 | 7.3 | 8.3 |
| Nut pocket depth = nut + 0.3 | **2.5** | **3.0** | **3.9** |

Always add the remaining thread engagement and clamped stack on top of these. Choose screw lengths so the full nut height is engaged.

## Owned hardware

From the original V10.4 notes:
- MYWISH M3, M4, M5 and M6 assortment, in lengths 8, 12, 16 and 20.
- LuKaiSen M3 female 6 mm steel standoffs, with M3 and #6-32 screws.
- The owner has since bought screws and filament for this build. Before adding anything to the BOM, check with him what's already on hand.
