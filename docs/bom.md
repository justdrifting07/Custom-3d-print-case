# Bill of materials (working list)

Check with the owner before adding anything, since he's already bought screws and filament. Don't recommend hardware he already owns.

## Owned
- All the PC parts listed in the README.
- TINMORRY metallic silver PETG.
- MYWISH M3, M4, M5 and M6 screw assortment (8, 12, 16 and 20 mm), with nuts and washers.
- LuKaiSen M3 female 6 mm steel standoffs, with M3 and #6-32 screws.

## To buy (from the current design)
| Item | Qty | For | Status |
|---|---|---|---|
| 2-part epoxy that bonds PETG | 1 small pack | Bonding the handle grip to the sides | Needed for print set 1 (unless already owned) |
| M5 threaded rod, about 310 mm (a 1 m rod cut in two works) | 2 | Pillar tie rods | Needed |
| Rubber feet | 4 | Base | Size to be chosen. The concept shows Ø22. |
| Orange guarded toggle switch (ARM) | 1 | Control panel | Not bought. Measure it before modelling the cutout. |
| Silver momentary push button (START) | 1 | Control panel | Not bought. Measure it before modelling the cutout. |
| Panel-mount USB-C and USB-A extensions to the board headers, plus a 3.5 mm audio extension | 1 each | Control panel | Not bought. Measure them before modelling. |
| M.2-to-PCIe x16 (x4) riser and a side-GPU bracket | – | Only if a second GPU is added later | Deferred |
| Metal tube, about 30 cm | 1 | Only if the handle is made load-bearing | Deferred |

## Print set 1 hardware (all from the owned kits)
See print/README.md for why each length was chosen:
- 9 × M3 × 6 + 6 standoffs, 9 × M3 nuts and 9 board screws.
- 6 × M4 × 20 button heads with washers and nuts (handle).
- 2 × M4 × 20 with washers and nuts (PCI post).
- 2 × M4 × 12 with nuts (retainer).
- 1 × M3 × 8 with a nut (GPU bracket).

## Optional
- An ESP32 relay module wired in parallel with START, as a backup for remote power-on. Wake-on-LAN is the main method; it needs ErP turned off and "Power On By PCI-E" turned on in the BIOS.
