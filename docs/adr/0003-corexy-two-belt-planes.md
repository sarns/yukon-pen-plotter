# 3. CoreXY drive with two non-crossing belt planes

- Status: Accepted
- Date: 2026-12-10

## Context

The plotter needs X/Y motion over A3 landscape (420 x 297 mm) with a light moving mass: only the pen carriage should move on the gantry. Two NEMA 17 motors drive the axes. In a CoreXY layout both belts normally cross or share a plane.

## Decision

CoreXY with two fixed NEMA 17 motors (17HS4417, 1.7 A, 40 mm) at the rear and two GT2 6 mm belts.

- Belt A runs in a plane 68 mm above the table, belt B in a plane 79 mm above the table. The belts do not cross. B is the mirror image of A.
- Pulleys: two 20T GT2 drive pulleys (5 mm bore) on the motors, six toothed 20T idlers with dual bearings, and two smooth idlers (belt back runs on them), one of each per gantry end.
- Belt length: A about 2.0 m, B about 2.1 m, plus ends. Buy at least 4.5 m.
- Belt A path: carriage, gantry-left idler, motor A (rear left), rear-right idler, front-right idler (180 degrees), gantry-right idler, carriage.
- The belt ends are clamped in the pen carriage, one slot per belt plane (four belt ends).

## Alternatives considered

Not documented at the time. The sources give no other kinematics that were compared. The only reference is a commercial kit (LY-Kit, A3, EUR 245.39 on AliExpress), listed as a price reference.

## Consequences

### Positive

- Both motors are fixed, so no motor cable moves with the gantry.
- Belts at different heights never touch each other.
- Travel is 430 x 332 mm in the model, enough for A3 landscape (420 x 297 mm).

### Negative

- Two belt planes make the carriage and the idler stack more complex (two clamp slots, 11 mm height difference).
- The shaft of motor A is only about 1 mm from belt B (calculated, 24 mm shaft). Not checked with real parts.
- Belt tension is set by sliding the front idler blocks a few millimetres. Whether the belts track well is unknown until the machine is built.

## Related

- [0009](0009-corner-bridges.md) (rear idler support)
- [0014](0014-idler-block-anti-rotation.md) (front idler blocks)
- [../design.md](../design.md)
- [../bom.md](../bom.md)
