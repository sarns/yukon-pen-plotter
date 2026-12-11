# 17. Four standard aluminium corner brackets S206WS20A

- Status: Accepted
- Date: 2026-12-10

## Context

The frame ([0005](0005-aluminium-extrusion-frame.md)) first used two inside brackets at the rear corners and two printed corner plates (70 × 18 × 4 mm, PETG) on the outside of the front corners. The front corners had no inside brackets because the pen travelled to the front profile at gy = 65, so inside angles did not fit there.

## Decision

Use four identical standard inside brackets 20 × 20 for slot 6 in all corners: alu-verkauf.de S206WS20A, €2.20 each.

- Each bracket takes one M5 × 8 with a T-nut in the inner slot of the side profile, and one in the inner slot of the front or rear profile.
- All four corners also keep the end-face screw M5 × 30 (DIN 912).
- The front limit of the gantry moves from gy = 65 to gy = 75. Y travel drops from about 337 to about 327 mm. A3 landscape needs 297 mm. The firmware limits were updated (`Y_MIN`, `Y_MAX`).
- A Ø 12 pen needs gy ≥ about 74 with the assumed bracket shape.
- The shop page gives no dimensions. The model assumes: leg 4 mm, cheeks 2.5 mm, hole Ø 5.5 at 12 mm from the inner corner. The product image shows a set with two screws and two hammer nuts. The text does not say so.

## Alternatives considered

- Two rear inside brackets and two printed front corner plates (first design). Replaced by identical standard parts, so no printed corner parts remain on the frame.

## Consequences

### Positive

- One part type for all corners, bought off the shelf.
- Fewer printed parts.

### Negative

- Y travel is about 10 mm shorter (about 327 mm).
- The bracket dimensions are assumed. Measure after purchase, and check that the pen stays clear in the front corners at gy = 75 before the first drawing. Otherwise raise `Y_MIN` in `config.py`.
- The delivery contents (screws, nuts) are not confirmed by the shop text.

## Related

- [0005 Frame 2020 slot 6](0005-aluminium-extrusion-frame.md)
- [0018 Homing Y before X](0018-homing-y-before-x.md)
- [0020 Hammer nuts](0020-hammer-nuts.md)
- [../design.md](../design.md), [../bom.md](../bom.md), [../verification.md](../verification.md), [../open-issues.md](../open-issues.md)
