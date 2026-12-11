# 10. Normally-closed endstops, X left and Y rear

- Status: Accepted (switch model changed by [0019](0019-kw4-endstop-switch.md))
- Date: 2026-12-10

## Context

After power-up the plotter must find its zero point by itself, so that the software is always calibrated to the same position. Steps per millimetre and squareness are measured separately with a drawn test figure.

## Decision

Two endstops, one for X and one for Y, wired as normally-closed (NC) contacts between signal and GND. A broken wire then reads as triggered.

- X is on the left. It triggers at `cx` = about -216. The carriage hits the gantry roller at `cx` = about -219 (hard stop), so about 3 mm of over-travel remain. The pen carriage's left edge triggers it.
- Y is at the rear. It triggers at `gy` = about 404. The Y carriage reaches the rail end at `gy` = about 407. The rear edge of the left gantry bracket triggers it.
- The endstops give the origin and the limits. While drawing, soft limits apply.
- With Y at the rear, the front limit stays at `gy` >= 75 and Y travel is about 327 mm (A3 needs 297 mm).

## Alternatives considered

- Y endstop at the front: not possible, the pen hits the frame there (originally at the frame brackets).
- Other combinations (X right, and so on): Not documented at the time.
- Normally-open wiring: not chosen. NC makes a cable break visible as a trigger. The reason for NC is stated in the design notes; no other option is described.

## Consequences

### Positive

- The machine homes without user action and the origin is repeatable.
- A cable break stops homing instead of letting an axis run into a hard stop.
- Both switch positions lie in places with free space (gantry end, rear profile).

### Negative

- The pen travels into the front-left corner when homing X. The homing order is therefore Y first (see [0018](0018-homing-y-before-x.md)).
- Only two switches: no upper limits other than soft limits while drawing.
- Position of the mounting holes relative to the lever was not measured on the real switch.

## Related

- [0018](0018-homing-y-before-x.md)
- [0019](0019-kw4-endstop-switch.md)
- [0013](0013-yukon-slot-assignment.md)
- [../design.md](../design.md)
- [../wiring.md](../wiring.md)
- [../../firmware/README.md](../../firmware/README.md)
