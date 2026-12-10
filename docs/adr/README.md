# Architecture Decision Records

This folder holds the Architecture Decision Records (ADRs) of the pen plotter. An ADR records one significant decision: the context, what was decided, the alternatives and the consequences. The approach is described in [0001](0001-record-architecture-decisions.md).

## Add an ADR

1. Copy [template.md](template.md) to `NNNN-kebab-title.md`, using the next free number.
2. Fill in all sections. Use the date of the decision. If a reason was not written down, say so.
3. Add a row to the index below.
4. To replace a decision, write a new ADR and set the old one to `Superseded by [NNNN](...)`. Do not delete the old ADR.

## Index

| No. | Title | Status |
|---|---|---|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted |
| [0002](0002-solidcraft-single-source.md) | SolidCraft model as single source for geometry | Accepted |
| [0003](0003-corexy-two-belt-planes.md) | CoreXY drive with two non-crossing belt planes | Accepted |
| [0004](0004-frame-2020-slot6.md) | 2020 slot-6 aluminium extrusion frame, 500 x 460 mm | Accepted |
| [0005](0005-mgn12h-rails-bohrers.md) | MGN12H linear rails from shop.bohrers.de | Accepted |
| [0006](0006-servo-pen-lift-springs.md) | Servo pen lift with spring-loaded pen holder | Accepted, amended by [0015](0015-steel-pins-from-below.md) |
| [0007](0007-endstops-nc-x-left-y-rear.md) | Normally-closed endstops, X left and Y rear | Accepted (switch model changed by [0018](0018-kw4-endstop-switch.md)) |
| [0008](0008-drag-chains.md) | Cable routing in two 7 x 7 mm drag chains | Accepted |
| [0009](0009-corner-bridges.md) | Corner bridges above the rear corner idlers | Accepted |
| [0010](0010-dlc32-fluidnc.md) | MKS DLC32 with FluidNC as controller | Superseded by [0011](0011-pimoroni-yukon.md) |
| [0011](0011-pimoroni-yukon.md) | Pimoroni Yukon with custom MicroPython firmware | Accepted |
| [0012](0012-yukon-slot-assignment.md) | Yukon slot assignment | Accepted |
| [0013](0013-c-shaped-gantry-plates.md) | C-shaped gantry plates instead of four separate plates | Accepted |
| [0014](0014-idler-block-anti-rotation.md) | Anti-rotation of the front idler blocks | Accepted |
| [0015](0015-steel-pins-from-below.md) | Pen-holder steel pins pressed in from below | Accepted |
| [0016](0016-standard-corner-brackets.md) | Four standard aluminium corner brackets S206WS20A | Accepted |
| [0017](0017-homing-y-before-x.md) | Homing Y first, then X | Accepted |
| [0018](0018-kw4-endstop-switch.md) | KW4-3Z-3 endstop switches | Accepted |
| [0019](0019-hammer-nuts.md) | Slot-6 hammer nuts instead of sliding T-nuts | Accepted |
| [0020](0020-din912-screw-lengths.md) | DIN 912 cap screws and screw length in slot 6 | Accepted |
| [0021](0021-soldered-servo-cable.md) | Servo cable soldered instead of extension lead | Accepted |
| [0022](0022-yukon-mount-no-dc-jack.md) | Yukon mount without panel DC jack | Accepted |
