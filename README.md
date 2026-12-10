**Current status (2026-12-10):** print set 1, the motherboard tray and the rolled-ribbon handle, is ready to print. See [print/README.md](print/README.md), [the analysis](docs/tray-analysis.md) and [the latest handoff](docs/CLAUDE-HANDOFF.md). The pedestal comes next.

# Custom 3D-printed PC case ("G5 Edition")

This is an open-frame PC case, printed in silver PETG and inspired by the Power Mac G5. It is designed around one specific build (listed below). This repository holds everything needed to finish the design: the decisions made so far, the measurements taken from the real parts, the fastener test results, the design rules, the current 3D concept and the original V10.4 CAD.

**Status (2026-12-10): the look is approved (rolled-ribbon handle). Print set 1 (tray + handle) is ready but not load-tested yet. The pedestal, shelves and base are still concept only.**

## Start here (for a person or an AI picking this up)

1. [docs/HANDOFF.md](docs/HANDOFF.md): current state, what's decided, what's open, and the next steps in order.
2. [docs/design-rules.md](docs/design-rules.md): rules every part must follow, such as print orientation, reachable fasteners, no RGB, and never inventing measurements.
3. [docs/measurements.md](docs/measurements.md): measured motherboard, socket and slot positions, and component sizes.
4. [docs/fasteners.md](docs/fasteners.md): fastener coupon results and the hole, recess and nut-pocket sizes to use.
5. [docs/layout.md](docs/layout.md): the current layout and dimensions from the concept model.
6. [docs/structure.md](docs/structure.md): how the pillar and joints carry load, with the hand calculations.
7. [docs/printing.md](docs/printing.md): printer, filament settings, plate limits.
8. [docs/bom.md](docs/bom.md): parts owned, parts to buy, and open hardware questions.
9. [docs/decision-log.md](docs/decision-log.md): what was tried and rejected, so it isn't repeated.

## The build

| Part | Model | Key size |
|---|---|---|
| CPU | AMD Ryzen 7 9800X3D | AM5 |
| Motherboard | ASUS TUF GAMING B850-E WIFI | ATX 305 × 244 mm |
| GPU | NVIDIA RTX 3080 Founders Edition | 285 × 112 mm, 2-slot, 12-pin power |
| CPU cooler | Cooler Master Hyper 612 APEX | 127 × 114 × 159 mm |
| PSU | MSI MPG A850GS PCIE5 | 150 × 150 × 86 mm, 3× PCIe 8-pin + 1× 16-pin |
| RAM | T-Force DDR5, 2 sticks | |
| Printer | Bambu Lab H2C | see printing.md |
| Filament | TINMORRY metallic silver PETG | |

## Repository layout

```
docs/                 all design documentation (start with HANDOFF.md)
docs/img/             renders and the measurement photo
concept/              interactive three.js look concept (open concept/index.html through a local web server)
print/                print-ready STL/STEP (print set 1) with hardware and assembly notes
engineering/          CadQuery sources (tray, handle) and the load analysis
reference/V10.4/      the original V10.4 engineering draft: CadQuery build.py, validate.py, STL/STEP, checks.json
```

To view the concept locally, run `cd concept && python3 -m http.server 8000`, then open http://localhost:8000. It needs WebGL. three.js r160 is vendored in `concept/lib` under the MIT license.

To rebuild V10.4, run `pip install cadquery numpy trimesh`, then `python reference/V10.4/build.py` and `python reference/V10.4/validate.py`.
