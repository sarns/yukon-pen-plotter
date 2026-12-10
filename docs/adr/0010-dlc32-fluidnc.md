# 10. MKS DLC32 with FluidNC as controller

- Status: Superseded by [0011](0011-pimoroni-yukon.md)
- Date: 2026-12-10

## Context

The plotter needs a controller for two stepper motors, a servo and two endstops that accepts G-code. The first design state listed an ESP32 board with FluidNC and TMC2209 drivers. The budget is about EUR 300.

## Decision

The first controller choice was the MKS DLC32 V2.1 (ESP32) running FluidNC, with two TMC2209 drivers.

- FluidNC configures CoreXY. The servo is on `gpio.22` (probe socket) as an `rc_servo` on axis Z with 5 mm travel: Z5 is pen up, Z0 is pen down.
- Homing runs with `$H`.
- This variant was about EUR 54 cheaper than the Yukon variant.
- Open points when it was dropped: DIP-switch microstepping (1/16, from the manual and not confirmed), pull-ups on the endstop inputs (GPIO34 to 39 have none), and the 5 V supply for the servo.
- It was never tested. The firmware files were written but not run on hardware.

The FluidNC/DLC32 firmware has been removed from this repository. This ADR is its only record.

## Alternatives considered

- Pimoroni Yukon: chosen later, see [0011](0011-pimoroni-yukon.md).

## Consequences

### Positive

- Lowest cost: about EUR 54 less than the Yukon variant.
- FluidNC is a ready-made firmware with a web interface, G-code planner and Z as servo axis.

### Negative

- Why the project switched to the Yukon is not documented in the sources.
- Never built or tested. The open points above were never resolved.
- Superseded, so no longer maintained.

## Related

- [0011](0011-pimoroni-yukon.md)
- [0006](0006-servo-pen-lift-springs.md)
- [../bom.md](../bom.md)
