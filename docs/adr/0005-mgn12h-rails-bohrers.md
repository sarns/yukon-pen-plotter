# 5. MGN12H linear rails from shop.bohrers.de

- Status: Accepted
- Date: 2026-12-10

## Context

The gantry runs on two Y rails and the pen carriage on one X rail. Rails are the largest single item in the first price estimate. The first bill of materials used roboter-bausatz.de (RB): 2 x 400 mm for EUR 37.61 each and 1 x 500 mm for EUR 27.85, EUR 103.07 together. The 500 mm rail was not available there.

## Decision

Three MGN12H rails, each with one carriage, from shop.bohrers.de:

- 2 x 400 mm (Y) at EUR 23.00 each.
- 1 x 500 mm (X) at EUR 27.00.
- Total EUR 73.00 (RB: EUR 103.07).

The X rail must be at least about 484 mm long: the carriage reaches x = +/-241.7 at `cx` = +/-219. A 450 mm rail is too short.

## Alternatives considered

- RB rails: EUR 30.07 more, and the 500 mm rail was not available.
- AliExpress rails: no prices could be read, and delivery of copies usually takes 4 to 8 weeks (noted in the bill of materials, not checked).
- A 450 mm X rail: too short, see above.

## Consequences

### Positive

- EUR 30.07 cheaper than the RB set, and all three lengths are in stock.
- Shipping is free above EUR 50 order value (shop page dated 2018).

### Negative

- Quality is uncertain. The shop says the rails run heavier than HIWIN, and the origin is not stated. Three customer reviews (2019/20) mention rough running. The bill of materials says to test-run each carriage on its rail after unpacking.
- Thread depth in the carriages was not checked. Screws that are too long must be shortened.
- Rails are fixed with M3 hammer nuts in the profile slot, so rail mounting depends on nut fit (see [0019](0019-hammer-nuts.md)).

## Related

- [0004](0004-frame-2020-slot6.md)
- [0019](0019-hammer-nuts.md)
- [../bom.md](../bom.md)
- [../open-issues.md](../open-issues.md)
