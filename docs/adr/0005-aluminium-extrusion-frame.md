# 4. 2020 slot-6 aluminium extrusion frame, 500 x 460 mm

- Status: Accepted
- Date: 2026-12-10

## Context

The frame carries the Y rails, the motors, the idlers and the paper area. It must be stiff enough for belt tension and cheap to buy and cut. The bill of materials is read from shops, so profile length and cut service matter.

## Decision

The frame is built from 2020 aluminium extrusion with slot 6, bought cut to length at alu-verkauf.de (AV):

- 4 pieces of 460 mm (two sides, front, rear), silver anodised, EUR 3.13 each.
- 1 piece of 500 mm for the gantry.
- Outer frame size 500 x 460 mm.

The corners are screwed through the end faces and reinforced with standard angle brackets (see [0016](0016-standard-corner-brackets.md)).

Slot 6 sets the screw length rule: in a slot-6 profile a screw runs onto the slot bottom if it is longer than clamping thickness plus about 4 mm, so it never clamps. See [0020](0020-din912-screw-lengths.md).

## Alternatives considered

Not documented at the time. The first design state already used 2020 profile. The sources do not compare other profile sizes or slot widths.

## Consequences

### Positive

- Profiles are cut to size by the shop (total length 2.34 m, EUR 15.88).
- Slots take hammer nuts, so parts can be placed anywhere (see [0019](0019-hammer-nuts.md)).
- The rear and side profiles give space for motor mounts, idler blocks and the Yukon mount.

### Negative

- Slot 6 limits fastener choice. Screw lengths are critical and were corrected after the first model.
- The core bore of the purchased profile must be checked before tapping M5 (about 4.2 mm is usual).
- The slot profile is modelled in simplified form (four slots, rectangular chamber, core bore 4.2 mm).

## Related

- [0016](0016-standard-corner-brackets.md)
- [0019](0019-hammer-nuts.md)
- [0020](0020-din912-screw-lengths.md)
- [../design.md](../design.md)
- [../bom.md](../bom.md)
