# Yukon Pen Plotter

A DIY A3 pen plotter. It uses a CoreXY belt drive, a 2020 aluminium extrusion frame (slot 6) and 3D-printed PETG parts. A Pimoroni Yukon (RP2040) runs custom MicroPython firmware that takes G-code over USB. The mechanics are modelled in SolidCraft, a parametric CAD program.

**Status (2026-12-10):** designed, not built. Frame, belt drive, pen carriage, endstops, fasteners and cable routing are modelled. The firmware is written and simulated on a PC only. Nothing has been built or tested on real hardware.

![Overview](docs/images/overview-iso.png)

![Travel](docs/images/travel.gif)

## Key specs

| Item | Value |
|---|---|
| Drawing area | A3 landscape, 420 × 297 mm |
| Travel | approx. 430 × 327 mm |
| Frame | 500 × 460 mm |
| Footprint including motors | approx. 564 × 534 mm |
| Kinematics | CoreXY: 2 fixed NEMA17 motors at the rear, 2 GT2 belts in two planes |
| Guides | MGN12H linear rails (2 × 400 mm Y, 1 × 500 mm X) |
| Pen lift | Servo MG90S with spring-loaded pen holder |
| Controller | Pimoroni Yukon (RP2040, MicroPython), 2 DRV8424P stepper modules, servo module, input module |
| Homing | 2 endstops (X left, Y rear) |
| Printed parts | 16 parts, own printer with bed of 220 mm or more |
| Cost | approx. €390 including shipping, of which approx. €56 is estimated; about €90 over the €300 budget |

## Repository layout

```
README.md              this file
docs/                  documentation (see below)
docs/adr/              architecture decision records
docs/images/           images
cad/                   SolidCraft model and STEP export
print/                 STL files of the printed parts
firmware/README.md     commissioning guide
firmware/src/          config.py, gcode.py, main.py, plotter.py (copied to the Yukon)
firmware/tools/        send.py, simulation.py (run on the PC)
firmware/examples/     test-square.gcode
```

## Documentation

- [Mechanical design](docs/design.md): frame, belts, pen carriage, electronics placement, printed parts, fasteners
- [Bill of materials](docs/bom.md): quantities, shops, prices
- [Exploded view](docs/exploded-overview.pdf): A3 drawing, labelled with BOM positions
- [Wiring](docs/wiring.md): connections, cable lengths, pin assignment
- [Verification](docs/verification.md): what was checked in CAD
- [Open issues](docs/open-issues.md): open points and known risks
- [Architecture decision records](docs/adr/README.md): why the design is the way it is
- [Firmware and commissioning](firmware/README.md)

## Getting started

Nothing is built yet, so this is the planned order:

1. Print the parts in [print/](print/) (see [design.md](docs/design.md#printed-parts)).
2. Order the parts from the [bill of materials](docs/bom.md). Note the open points in [open-issues.md](docs/open-issues.md).
3. Assemble the frame and drive, then wire it as described in [wiring.md](docs/wiring.md).
4. Install the firmware and commission the machine with [firmware/README.md](firmware/README.md).
