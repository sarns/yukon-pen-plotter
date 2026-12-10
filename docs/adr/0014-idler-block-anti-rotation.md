# 0014. Anti-rotation of the front idler blocks

- Status: Accepted
- Date: 2026-12-10

## Context

The front idler blocks sit in the upper slot of the side profiles. The belt pulls on the idler, and the idler axle is held on one side only. With a single screw the block would turn around that screw. The block must still slide in Y so that the belts can be tensioned. Only a few millimetres of travel are needed.

## Decision

Each block is fixed with two M5 screws in the upper slot, 15 mm apart. In addition, a slot key (feather key) of 5.8 × 1.5 mm runs under the block over its full length in the slot opening.

- The second screw sits on a 5 mm foot behind the block. The foot reaches to y = 29.5. The Y rail starts at y = 30.
- To tension, loosen the screws and push the block forward in the slot, then tighten.

## Alternatives considered

Not documented at the time. The design record only states the chosen solution.

## Consequences

### Positive

- Belt tension cannot turn the block around a screw.
- The block stays slidable in Y for tensioning.

### Negative

- The foot ends 0.5 mm before the rail start. This is a small clearance.
- The front idlers are the only idlers with a one-sided axle (M5 × 16 into a thread insert in the block, lever about 5 mm). The design assumes this is acceptable at about 50 N belt pull. Whether the idler tilts under load is only visible after assembly. If so, add a bridge as at the rear ([0009](0009-corner-bridges.md)).

## Related

- [0003 CoreXY with two belt planes](0003-corexy-two-belt-planes.md)
- [0009 Corner bridges](0009-corner-bridges.md)
- [0019 Hammer nuts](0019-hammer-nuts.md)
- [../design.md](../design.md), [../open-issues.md](../open-issues.md)
