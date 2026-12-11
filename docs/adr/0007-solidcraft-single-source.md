# 7. SolidCraft model as single source for geometry

- Status: Accepted
- Date: 2026-12-10

## Context

The plotter is designed in SolidCraft, a parametric CAD program. The model contains the frame, belts, printed parts, fasteners and a simplified Yukon controller. Printed parts are exported as STL files, and the whole model is exported as STEP for other CAD programs.

## Decision

`cad/yukon-pen-plotter.sc` is the master. The STEP export (`cad/yukon-pen-plotter.step`) and the STL files in `print/` are derived from it. After every model change they must be re-exported.

Key model parameters:

- `gy`: gantry Y position (the pen centre is at y = gy - 40).
- `cx`: carriage X position.
- `servo`: pen lift angle, -20 degrees pen down, +20 degrees pen up.

The model contains two motion studies, "Verfahrweg" (travel to all four corners) and "Stifthub" (pen lift).

The Yukon model from GrabCAD is used in the CAD file only. It is not redistributed with this repository, because its license is unclear.

## Alternatives considered

Not documented at the time. The sources do not say why a parametric master model was chosen over separate drawings or hand-edited meshes.

## Consequences

### Positive

Benefits evident from the repository:

- Parameters `gy`, `cx` and `servo` move the whole mechanism, so clearances can be checked in any position. The interference check ran on a grid over the full travel range (see [../verification.md](../verification.md)).
- Motion studies show travel and pen lift.
- Printed parts can be compared with the model (volume and position of all 16 STL files).
- Limits such as `gy` >= 75 and the X rail length come from the model, not from estimates.

### Negative

- STEP and STL files can silently go out of date if someone forgets to re-export.
- The model needs SolidCraft. The STEP file is the fallback for other programs.
- The Yukon model is not in the repository. Anyone rebuilding the CAD file needs to fetch it from GrabCAD.
- Some parts are simplified: slot-6 profiles, T-nuts as boxes, drag chains as box envelopes.

## Related

- [../design.md](../design.md)
- [../verification.md](../verification.md)
- [../open-issues.md](../open-issues.md)
