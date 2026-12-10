# 0013. C-shaped gantry plates instead of four separate plates

- Status: Accepted
- Date: 2026-12-10

## Context

Each end of the gantry profile carries two belt idlers (toothed and smooth) on a vertical M5 axle. The first design used four separate plates: a lower and an upper plate at each end. The upper plates hung only on the two axle screws. Under belt tension they could tilt, with both axles together.

## Decision

Lower and upper plate are one printed part per side (`gantry-plate-left`, `gantry-plate-right`), shaped like a C. A 4 mm web at the back joins the two plates.

- Web length: 27 mm on the left, 12 mm on the right. On the right, the X drag chain reaches the plate when the carriage is at the far right.
- Fixing to the profile: two M4 countersunk screws into the upper slot at x = ±236.5 and ±226, 10.5 mm apart so that two T-nuts fit side by side.
- The inner screw sits on a tongue of 13 × 20 × 5 mm reaching to x = ±219. Further out there is no room for a T-nut before the profile end, and the countersink would cut the nut pocket of the idler.
- The nut of each M5 × 30 axle sits in a hex pocket in the lower plate. The pocket is turned so that it does not cut the M4 countersinks.
- Idler and sleeves are pushed in from the front. The part is printed lying on the web.

## Alternatives considered

- Four separate plates. Rejected because the upper plates could tilt under belt tension.

## Consequences

### Positive

- The upper axle support cannot tilt independently of the lower plate.
- Two parts instead of four. Fewer fasteners and less assembly.

### Negative

- Clearances are small: about 1.6 mm between web and idler, and 1.3 mm (left) or 2.3 mm (right) between web and belt. Measure the idlers before printing.
- The two M4 T-nuts sit 0.5 mm apart. This holds for nuts up to 10 mm long. Longer nuts do not fit.
- Printing on the web needs the lying orientation.

## Related

- [0003 CoreXY with two belt planes](0003-corexy-two-belt-planes.md)
- [0008 Drag chains](0008-drag-chains.md)
- [0020 DIN 912 screw lengths](0020-din912-screw-lengths.md)
- [../design.md](../design.md), [../open-issues.md](../open-issues.md)
