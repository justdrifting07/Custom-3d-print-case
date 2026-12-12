> **Frame note (2026-12-12):** coordinates in this file use the old frame, which had the board mirrored (CPU end at -X). Exported parts flip x (MIRROR_X), so the real socket is at x about +61 in the printed tray.

# Measurements (taken from the real parts)

## Coordinate frame (same as V10.4 and the concept)

- **Units:** mm.
- **Axes:** X runs left/right, +Y points toward the front, Z points up.
- **Tray-local frame:** the tray's top surface is Z = 0. In the assembly, the tray is rotated −15° about X.
- **Board placement:** the board is centred on the tray, spanning x −152.4 to +152.4 and y −121.92 to +121.92.
- **Board edges:**
  - Rear I/O edge: y = −121.92.
  - CPU end: −X.
  - Slot end (the SATA/header edge): +X.

## Motherboard: ASUS TUF GAMING B850-E WIFI

### Mounting holes

**Confirmed on the real board (2026-12-08):** the printed fit gauge's holes line up with the board's holes. Candidate pattern from V10.4, in inches converted to mm:

```
x = -152.4 + (0.65 + dx) * 25.4
y = -121.92 + (0.4 + dy) * 25.4
(dx, dy) in (0,0) (3.1,0) (4.9,0) (11.1,0.9) (0,6.1) (4.9,6.1) (11.1,6.1) (0,8.95) (4.9,8.95) (11.1,8.95)
```

(3.1, 0) is a historical extra ATX location. We never confirmed whether the B850-E uses it, so don't rely on it as a mounting point.

### Socket and slot (ruler and tape, ±2–3 mm)

| What | Reading | Notes |
|---|---|---|
| AM5 socket metal frame width | ~71–72 mm | Socket centre is ~36 mm in from the frame edge. |
| Rear I/O edge to near edge of socket frame | **85 mm** | The owner corrected an earlier 100 mm reading to 85. |
| Slot-end short edge (SATA end) to near edge of socket frame | **7 in = 177.8 mm** | Measured along the board's long axis. |
| Slot-end short edge to centre of the silver PCIe 5.0 x16 slot | **just under 5 in, about 125 mm** | Agrees within ~4 mm with what the socket readings predict. |

Derived, in the tray frame:

- **Socket centre:** about 214 mm from the slot-end edge, which is about 91 mm from the CPU-end edge, at x ≈ −61. It is about 121 mm from the I/O edge, at y ≈ −1.
- **Main x16 slot centreline:** x ≈ +27, running along Y. It is about 89 mm from the socket centre. This is ATX slot position 2, not slot 1.
- V10.4 had **assumed** the socket was 101 mm from the CPU end and 94 mm from the I/O edge (cooler at x −51, y −28). Use the measured values instead. **Re-check cooler, handle and GPU clearances with them.**
- **Uncertainty:** the AM5 frame isn't square, so it's unclear which frame side the 71–72 mm width was measured on. Treat the socket centre as ±3 mm until a cooler test-fit is done.

### Other

- An M.2_1 heatsink sits between the socket and the x16 slot.
- The second x16-length slot is **PCIe 4.0 x1** from the chipset.
- M.2 slots:
  - M.2_1: Gen5 x4, from the CPU.
  - M.2_2: Gen4 x4, from the CPU.
  - M.2_3: Gen4 x4, from the chipset.

The photo the owner used for the ruler readings, marked up with the two lines, is at `img/socket_ruler_lines.jpg`.

## Component envelopes (manufacturer specs)

| Part | Size (mm) | Notes |
|---|---|---|
| RTX 3080 FE | 285 × 112, 2-slot | Uses a 12-pin power connector. Mounted front to back, bracket at the rear. |
| Hyper 612 APEX | 127 × 114 × 159 tall | Fans blow toward the rear I/O. |
| MSI MPG A850GS PCIE5 | 150 × 150 × 86 | Modular sockets face the front in the concept. |
| ATX board | 304.8 × 243.84 | |

Sources: the ASUS, MSI, Cooler Master and NVIDIA spec pages listed in `reference/V10.4/README.md`.

## Fastener hardware (measured with calipers)

See fasteners.md.
