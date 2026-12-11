# 12. Corner bridges above the rear corner idlers

- Status: Accepted
- Date: 2026-12-10

## Context

In the first model the rear corner idlers stood on a single M5 screw with no support above. Belt tension could bend the axle. The first notes said to add a bridge if the axle gives way.

## Decision

Each rear corner idler axle is supported above by a printed corner bridge (left and right), as well as below by the motor mount.

- The axle is an M5 screw through the bridge into a threaded insert in the motor mount: M5 x 25 on the left and M5 x 35 on the right.
- The bridge foot is fixed to the motor mount from below with an M3 x 10 screw into a threaded insert. M3 x 12 would hit the end of the insert bore.
- Washers and spacer sleeves keep the idler at belt height and touch only the inner ring.
- The front idlers stay cantilevered: the axle is an M5 x 16 screw from above into an insert in the idler block, about 5 mm lever above the block, about 50 N belt pull. This is considered uncritical. If the pulley tilts or the belt wanders, a bridge like the rear one is to be added.

## Alternatives considered

- No bridge at the rear (first state): the axle would be cantilevered and could tilt under belt pull.
- Bridges at the front too: not done. The cantilever is considered uncritical there.

## Consequences

### Positive

- Rear axles are supported on both sides.
- Parts are simple printed pieces and screws.

### Negative

- The bridge arm is a 5 mm thick PETG cantilever over about 20 mm. Whether it is stiff enough under belt tension is not calculated.
- Front idlers are unverified until the machine runs.

## Related

- [0008](0008-corexy-two-belt-planes.md)
- [0015](0015-idler-block-anti-rotation.md)
- [../design.md](../design.md)
- [../open-issues.md](../open-issues.md)
