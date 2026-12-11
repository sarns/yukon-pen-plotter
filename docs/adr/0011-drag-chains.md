# 11. Cable routing in two 7 x 7 mm drag chains

- Status: Accepted
- Date: 2026-12-10

## Context

The servo and the X endstop move with the pen carriage. The X endstop cable and the servo cable need guidance along the gantry and onto the moving Y carriage. The first model listed this as missing ("needs a chain or a loop").

## Decision

Two drag chains, 7 x 7 mm inner size, bending radius 18 mm, from one metre of chain:

- X chain, about 290 mm: lies behind the gantry profile on a 20 x 20 x 2 mm aluminium angle, 250 mm long. Fixed end at x = 0 on the angle, moving end under a plate on top of the pen carriage.
- Y chain, about 245 mm: lies outside on the left on the table. Fixed end on the Y chain mount at the left profile, moving end on an arm of the left gantry bracket.
- Cables are 24 AWG silicone wire. Cable ties guide the cables along the gantry from the X chain to the Y chain. The X endstop cable joins there.
- In the model, the chains are box envelopes that follow `cx` and `gy`, not real chain geometry.

## Alternatives considered

- A cable loop is mentioned in the first notes as an option next to a chain. The reason for choosing chains was not documented.

## Consequences

### Positive

- Cables follow the moving parts with a defined bending radius.
- Chain envelopes in the model make collisions visible in all positions.

### Negative

- Chain dimensions and bending radius must be compared with the purchased chain, otherwise holder heights need adjusting.
- The chain price is an estimate (EUR 6.00).
- At the assembly the belt clamps on the pen carriage must be tightened before the X chain is attached, because the chain end covers the upper clamp screws.
- On the right, the X chain reaches the gantry plate with the carriage fully right. That is why the right plate web is shorter (see [0014](0014-c-shaped-gantry-plates.md)).

## Related

- [0014](0014-c-shaped-gantry-plates.md)
- [0022](0022-soldered-servo-cable.md)
- [../design.md](../design.md)
- [../wiring.md](../wiring.md)
- [../bom.md](../bom.md)
