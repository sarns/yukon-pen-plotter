# 6. Custom parts are 3D-printable

- Status: Accepted
- Date: 2026-12-11

## Context

The plotter needs custom parts such as motor mounts, idler blocks, gantry plates and the pen carriage. A printer with a bed of 220 mm or more is available.

## Decision

Every custom part must be printable on an own 3D printer with a 220 mm bed. Everything else is a standard part that can be bought. The proposed settings are PETG, 4 perimeters and 40 % infill.

## Alternatives considered

Not documented at the time.

## Consequences

### Positive

- No machined or externally made parts. Parts can be changed and reprinted quickly.
- The STL files in `print/` are all that is needed besides the bought parts.

### Negative

- Stiffness and press fits depend on the printer and the material and must be tested, for example the corner bridges and the pen-holder pins.
- Part size is limited by the print bed.
- Some parts need supports.

## Related

- [0007](0007-solidcraft-single-source.md) (STL export)
- [0012](0012-corner-bridges.md), [0014](0014-c-shaped-gantry-plates.md), [0016](0016-steel-pins-from-below.md)
- [../design.md](../design.md#printed-parts)
