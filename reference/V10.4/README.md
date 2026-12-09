# G5 V10.4 engineering draft — NOT manufacturing release

Units mm. X left/right, Y positive toward front, Z up. Tray-local parts have top plane Z=0; assembly rotates tray -15 degrees around X. Assembly STEP contains simplified hardware envelopes, not vendor CAD. Parts marked NOT_RELEASED must not be printed for installation. No structural rating or FEA is claimed.

## First prints only
- 01_ATX_candidate_fit_gauge: 2 mm skeletal template from legacy ATX v2.01 figure 3. Candidate locations only, including an extra historical location. Compare against the actual ASUS PCB without forcing screws, and never power the board on this gauge. Mark only actual mounting holes. Check GPU bracket and I/O orientation physically; the historical coordinate orientation is a design assumption.
- 02_fastener_coupon: four positions left to right M3, M4, M5, loose M4. Through holes 3.4/4.5/5.5/4.7; hex pockets 5.8/7.3/8.3/7.6 across flats; cap recesses 6/7.6/9/7.9 diameter, 4 deep. Test actual nuts and screws. Recesses do not yet include washer stack or full M5 head depth. Print flat; check nut bridge quality. Use TINMORRY PETG settings from spool; dry per vendor. No structural load test on coupon alone.

## Design and findings
- 320 x 280 x 16 tray with 24 mm underside ribs; solid geometric volume ~1.94 L, ~2.46 kg if entirely solid assuming density 1.27 g/cm3. Actual sliced mass unknown. Left nozzle nominal width 325 mm; 2.5 mm each side before brim, insufficient margin for typical brim. Consider splitting tray or changing orientation/width after actual slicer check. Full handle envelope exceeds single nozzle width; split at concealed joints or print diagonally only if slicer verifies fit.
- Side arm and handle centers widened from ±152 to ±162 to remove calculated intersections with simplified board. Their feet now require an engineered keyed attachment to tray edge; not yet provided. Handle decorative, never lift PC by it.
- PSU 150 x 150 x 86, centered at Y=-153, 29 mm nominal gap between PSU body and dock envelope. Rear projects 88 mm beyond nominal tray edge. Cradle has open fan area, but attachment to tray, factory screw flange, actual cable plug clearance and feet are NOT modeled or verified. No mains modification. Route factory AC cord in open rear pillar, separate from low-voltage control wiring, with abrasion protection and strain relief.
- Estimated CG uses assumed component masses/locations (see validate.py). No final base stability conclusion; actual base, shelf loads, feet, cable pull and component weights required. Do not use prior proof-load target as load rating.
- Hardware: MYWISH M3/M4/M5/M6, lengths 8/12/16/20; LuKaiSen M3 female 6 mm steel standoffs, M3 and #6-32 screws. Need actual screw head, washer, nut and standoff measurements and PSU permitted penetration. Standoff boss height provisionally 4 mm. All structural joints need captive metal nuts, sufficient clamped stack and thread engagement. No extra purchases recommended yet.

## Remaining release gates
Actual board hole coordinates, socket and PCIe slot positions, GPU bracket geometry, actual power button and rubber foot dimensions; PSU flange and cable clearances; dock interface and balance with exact pedestal; joints, standoff bosses, foot geometry, assembly sequence; slicer plates and mass; material test/creep and temperature testing. No full collision validation or FEA done. Only selected envelope pairs checked, see checks.json. No physical tests performed. Target loaded PETG below 40 C as provisional conservative design criterion, not certified limit. Use a nonflammable test surface and supported dead weights, not electronics, for mechanical testing.

## Sources
ASUS https://www.asus.com/motherboards-components/motherboards/tuf-gaming/tuf-gaming-b850-e-wifi/techspec/
ATX https://scidyne.com/ftp/ref_info/atx_201.pdf (figure 3, page 11)
MSI https://ca.msi.com/Power-Supply/MPG-A850GS-PCIE5/Specification
Cooler Master https://www.coolermaster.com/en-global/products/hyper-612-apex.html
NVIDIA https://www.nvidia.com/en-eu/geforce/graphics-cards/30-series/rtx-3080/
H2C https://www.digitmakers.ca/products/bambu-lab-h2c

Rebuild using Python with cadquery, numpy, trimesh: python build.py then python validate.py. STEP editable in FreeCAD; source is parametric Python. No 3MF/G-code generated.
