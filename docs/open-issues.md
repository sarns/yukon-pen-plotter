# Open issues

State: 2026-12-10. Nothing is built. Every item below is open.

## Time-critical

- [ ] Pimoroni EU order deadline: 16.12.2026.
- [ ] PETG filament (BOM pos 25) is currently not available. Find an alternative before printing.

## Frame

- [ ] Frame brackets S206WS20A: dimensions and scope of delivery are not on the shop page, the model assumes them ([design.md](./design.md#frame-corners)). Measure after purchase. Before the first drawing check that the pen stays clear in the front corners at `gy` = 75. Otherwise raise `Y_MIN` in `config.py`.
- [ ] Slot nuts are simplified as boxes with a 3.6 mm deep chamber. The screw lengths apply to flat slot nuts for slot 6. Check the height when buying.
- [ ] Fit of the slot nuts from roboter-bausatz.de: the M4 nuts are listed for "V-Slot", and a review says the M3 hammer nuts did not fit the shop's profiles. The profile comes from alu-verkauf.de. Order a few extra and test before assembly.
- [ ] Fit of the hammer nuts in the AV profiles ([ADR 0020](./adr/0020-hammer-nuts.md)) is not tested.
- [ ] Gantry plates: the two M4 slot nuts sit 0.5 mm apart. That holds for slot nuts up to 10 mm long, longer ones do not fit.

## Motion

- [ ] Thread depth in the MGN12H carriage is not checked. Shorten M3 screws that are too long.
- [ ] Gantry plates: approx. 1.6 mm remain between web and roller, and 1.3 mm (left) or 2.3 mm (right) between web and belt. Measure the rollers first.
- [ ] Roller dimensions are assumed (width 9 mm, flange Ø 18 mm). Measure the purchased rollers before printing.
- [ ] Front idler rollers are supported on one side only. Whether the roller tilts and the belt wanders shows only after assembly. If so, add a bridge as at the rear.
- [ ] Corner bridges: the arm is a 5 mm thick PETG cantilever over approx. 20 mm. Its stiffness under belt tension is not calculated.
- [ ] Motor shaft length 20 to 24 mm. Calculated, only approx. 1 mm remains between the shaft of motor A (24 mm) and belt B.

## Pen carriage

- [ ] Servo and horn dimensions are assumed. The belt clamp with tooth grooves is untested. Print the carriage and pen holder first and test with the real parts.
- [ ] Spring rate of the pen holder is estimated. Check the contact force on the built machine.

## Electronics and firmware

- [ ] Firmware is simulated on a PC only (homing, CoreXY, test square, travel limits).
- [ ] Values marked `CHECK` in `config.py` must be set on the machine: motor direction, motor current, servo end positions.
- [ ] Unknown whether `OkayStepper` can deliver the step rate of up to 3200 microsteps/s per motor without jerking.
- [ ] Yukon model: it contains Big Motor and Proto modules instead of the stepper and servo modules. Height and position of the terminals of the real modules are not checked.
- [ ] KW4-3Z-3 endstop: position of the mounting holes relative to the lever is not measured. The holder assumes holes centred in the housing ([ADR 0019](./adr/0019-kw4-endstop-switch.md)).

## Wiring and cable routing

- [ ] Cable clips for the slot (two tracks, see [wiring.md](./wiring.md)) are not modelled in CAD.
- [ ] Cable exit at `chain-mount-y` is missing in CAD.
- [ ] Eyelet at `endstop-holder-y` is missing in CAD.
- [ ] Drag chains: the envelopes are boxes, not a real chain model. Compare chain dimensions and bending radius with 7 × 7 mm / R 18 when buying. Otherwise adjust the holder heights.

## BOM and ordering

- [ ] Small parts from the last two CAD steps (BOM pos 26–30) are estimated only.
- [ ] Total cost approx. €389, of which approx. €54 is estimated, about €89 over budget ([bom.md](./bom.md)). Pimoroni shipping from the UK is only visible at checkout (€10 assumed).
- [ ] The X rail must be at least approx. 484 mm long. A 450 mm rail is too short. The 500 mm rail is no longer available at roboter-bausatz.de, hence shop.bohrers.de.
- [ ] Nothing has been ordered, printed or built.
