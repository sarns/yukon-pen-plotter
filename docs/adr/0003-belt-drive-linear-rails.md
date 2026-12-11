# 3. Belt drive and linear rails

- Status: Accepted
- Date: 2026-12-11

## Context

The CoreXY plotter ([0002](0002-corexy-a3-plotter.md)) needs a way to transmit motor motion and to guide the gantry and the pen carriage.

## Decision

Both axes are driven by GT2 6 mm belts and guided by MGN12H linear rails, each with one carriage:

- 2 x 400 mm for Y.
- 1 x 500 mm for X. It must be at least about 484 mm long: the carriage reaches x = +/-241.7 at `cx` = +/-219. A 450 mm rail is too short.

## Alternatives considered

Not documented at the time. The sources compare no other drives or guide types.

## Consequences

### Positive

- Belts and rails are standard parts.
- The rails are screwed to the profiles with M3 hammer nuts, so no extra guide parts have to be built.

### Negative

- Rails are the largest single item among the mechanical parts. Quality differs between suppliers, so test-run each carriage on its rail after unpacking.
- Belt tension has to be set, and belt tracking is unknown until the machine is built.
- Thread depth in the carriages was not checked. Screws that are too long must be shortened.

## Related

- [0002](0002-corexy-a3-plotter.md)
- [0008](0008-corexy-two-belt-planes.md) (belt planes)
- [0015](0015-idler-block-anti-rotation.md) (belt tensioning at the front idlers)
- [0020](0020-hammer-nuts.md) (hammer nuts)
- [../bom.md](../bom.md), [../open-issues.md](../open-issues.md)
