# 6. Servo pen lift with spring-loaded pen holder

- Status: Accepted, amended by [0015](0015-steel-pins-from-below.md)
- Date: 2026-12-10

## Context

The pen must lift between strokes and press on the paper with a light, even force. Paper and pen height vary. The first design had a servo horn in a slot of the pen holder, a lift of about 7.5 mm, and no spring: the pen rested on the paper by its own weight.

## Decision

- Servo MG90S lifts the pen. In firmware it is the Z axis (`Z5` or `M5` lifts, `Z0` or `M3` lowers); end positions are set with `M280`.
- The pen holder slides on two 3 mm steel pins. It has a V-seat and an M4 clamp screw for pens of 8 to 12 mm diameter.
- Lift: 5.2 mm. A pin on the servo horn engages a slot in the holder and lifts it at the top edge of the slot. With the pen down, the pin hangs 2.3 mm free under that edge.
- One compression spring per steel pin (wire 0.3 mm, outer diameter 4 mm, free length 18 mm). The springs press the pen onto the paper. The free play lets paper or pen height vary by up to 2.3 mm.
- Estimated forces (spring rate 0.16 N/mm each is an estimate, not measured): about 1 N pen force, about 2.7 N to lift. The servo delivers about 18 N at the horn.
- In the model, `servo` = -20 degrees is pen down, +20 degrees is pen up. The lift is max(0; 11 mm * sin(`servo`) + 1.46 mm), so the holder lifts above about -7.6 degrees.

## Alternatives considered

- Lift by gravity only, no spring (the first design, lift 7.5 mm): replaced when the springs were added. The reason for the change was not documented at the time.
- Firmware pen control through spindle codes only: not documented for the Yukon. The FluidNC variant (see [0010](0010-dlc32-fluidnc.md)) used Z because common G-code generators emit Z moves.

## Consequences

### Positive

- Defined, light pen force and tolerance of 2.3 mm in paper or pen height.
- The servo has plenty of force margin (18 N against 2.7 N).
- G-code from common generators works unchanged.

### Negative

- The spring rate is estimated. Pens that press too hard scratch, then use a softer spring.
- Servo and horn dimensions are assumed. The servo has no position feedback.
- The pen position is unknown after power-up until the pen is lifted.

## Related

- [0015](0015-steel-pins-from-below.md) (how the pins are mounted)
- [0021](0021-soldered-servo-cable.md)
- [../design.md](../design.md)
- [../../firmware/README.md](../../firmware/README.md)
