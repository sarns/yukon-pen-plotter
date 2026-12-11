# 20. Slot-6 hammer nuts instead of sliding T-nuts

- Status: Accepted
- Date: 2026-12-10

## Context

The frame uses slot-6 profiles ([0005](0005-aluminium-extrusion-frame.md)). The first bill of materials listed sliding T-nuts M5 from alu-verkauf.de at €0.43 each. Sliding nuts must be pushed in from the profile end before assembly.

## Decision

Use hammer nuts (drop-in T-nuts) for slot 6 from roboter-bausatz.de: €0.20 each from 10 pieces. They can be inserted from above after assembly and turned with the screw. M5 needs 6 + 23 = 29 pieces, so the €0.20 tier applies to both lines together. M3 and M4 nuts also come from roboter-bausatz.de.

## Alternatives considered

- Sliding T-nuts from alu-verkauf.de (€0.43 each). They would have to be slid in from the profile end before assembly, and they cost more.

## Consequences

### Positive

- Cheaper (€0.20 against €0.43).
- Parts can be added or moved after the frame is assembled.

### Negative

- Fit is uncertain. The M4 nuts are listed for V-slot. A review of the M3 hammer nuts says they did not fit the shop's profiles. The profile here comes from alu-verkauf.de. Order spares and test before assembly.
- The screw lengths assume flat nuts for slot 6. Check the nut height when buying ([0021](0021-din912-screw-lengths.md)).
- The CAD model simplifies the nuts as blocks with a 3.6 mm deep chamber.

## Related

- [0005 Frame 2020 slot 6](0005-aluminium-extrusion-frame.md)
- [0021 DIN 912 screw lengths](0021-din912-screw-lengths.md)
- [../bom.md](../bom.md), [../design.md](../design.md), [../open-issues.md](../open-issues.md)
