# 0017. Homing Y first, then X

- Status: Accepted
- Date: 2026-12-10

## Context

The endstops are at X left and Y rear ([0007](0007-endstops-nc-x-left-y-rear.md)). The X switch is at the left end of travel. If X is homed while the gantry is still at the front, the pen sits in the front left corner. An overrun past the X switch would then hit the frame bracket there. The interference grid over the whole travel range (gy 75, 150, 230, 320, 404, 407 against cx −219, −215, −100, 0, 100, 215, plus the four corners with servo = +20°) found exactly one contact of the pen with a bracket: gy = 75, cx = −219.

## Decision

`home()` lifts the pen first, then homes Y before X.

1. Y: move towards the rear switch (`Y_SWITCH`). If the switch is already pressed, back off first. Approach fast, back off `BACKOFF_MM` (3 mm), approach again slowly. Set the Y position from the switch and back off 3 mm.
2. X: the same procedure towards the left switch (`X_SWITCH`).

After homing the pen is at about X3 Y326 (switch position plus the 3 mm back-off). Before homing only relative moves up to `MAX_MOVE_UNHOMED` (50 mm) are accepted. Home with button B on the Yukon or with `$H`.

## Alternatives considered

- **X first, then Y:** the order the firmware used before. Rejected because X would then be homed with the gantry wherever it stands, possibly at the front, where an overrun past the X switch hits the front left bracket.

## Consequences

### Positive

- The X approach happens with the gantry at the rear. The pen cannot reach the front left corner.
- The only grid collision is avoided in normal operation.

### Negative

- Homing takes two sequential moves.
- Safety depends on the order. An overrun at the X switch is still only about 3 mm from the stop of the pen carriage at cx ≈ −219.
- Homing is verified only in simulation on a PC.

## Related

- [0007 Endstops](0007-endstops-nc-x-left-y-rear.md)
- [0016 Corner brackets](0016-standard-corner-brackets.md)
- [../verification.md](../verification.md), [../../firmware/README.md](../../firmware/README.md)
