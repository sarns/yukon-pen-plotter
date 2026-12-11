# 2. CoreXY pen plotter in A3 format

- Status: Accepted
- Date: 2026-12-11

## Context

The goal is a DIY pen plotter that draws on A3 paper. The moving mass should be small: only the pen carriage should move on the gantry.

## Decision

We build a CoreXY plotter for A3 landscape (420 x 297 mm). Both motors are fixed at the rear. The belt layout is described in [0008](0008-corexy-two-belt-planes.md).

## Alternatives considered

Not documented at the time. The sources compare no other kinematics.

## Consequences

### Positive

- No motor moves with the gantry, so no motor cable moves either.
- Frame, rails and travel follow from one format requirement.

### Negative

- CoreXY needs two long belts and several idlers, and both motors take part in every X or Y move.
- The format sets the machine size: the frame is 500 x 460 mm.

## Related

- [0003](0003-belt-drive-linear-rails.md) (belts and guides)
- [0005](0005-aluminium-extrusion-frame.md) (frame)
- [0008](0008-corexy-two-belt-planes.md) (belt planes)
- [../design.md](../design.md)
