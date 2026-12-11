# 1. Record architecture decisions

- Status: Accepted
- Date: 2026-12-10

## Context

The plotter design has many decisions that depend on each other: belt layout, frame size, rails, controller, fasteners. The reasons are easy to lose. In the first repository they were spread over a README, a bill of materials and commit messages. Nothing has been built yet, so the notes are the only record of why the design looks the way it does.

## Decision

We record significant decisions as lightweight Architecture Decision Records (ADRs), in the style of Michael Nygard.

- ADRs live in `docs/adr/`, one file per decision, named `NNNN-kebab-title.md`.
- Numbers are four digits, assigned in order, never reused.
- The first numbers ([0002](0002-corexy-a3-plotter.md) to [0006](0006-3d-printable-parts.md)) hold the general decisions that set the design direction.
- Choosing a supplier is not an architecture decision. Shops and prices belong in [../bom.md](../bom.md).
- Each file follows [template.md](template.md): Status, Date, Context, Decision, Alternatives considered, Consequences, Related.
- Allowed statuses: `Accepted`, `Superseded by [NNNN](...)`, `Accepted, amended by [NNNN](...)`.
- A superseded ADR is kept and not edited except for its status line. The new ADR explains the change.
- The index is [README.md](README.md). It lists every ADR with title and status.

The ADRs up to [0023](0023-yukon-mount-no-dc-jack.md) were written retrospectively on 2026-12-10 from the design notes of the first repository (README, bill of materials, wiring and commissioning notes, and the commit history). They are dated with the day they were recorded, not the day the decision was made. Where the original reason was never written down, the ADR says so. On 2026-12-11, before anything was built, the list was restructured once: general decisions were moved to the top, the supplier and discarded-controller records were removed, and the numbers were reassigned.

## Alternatives considered

- Keep decisions only in the design documents: Not documented at the time. The design documents describe the current state, not what it replaced.
- Rely on the git history: commit messages list what changed, rarely why.

## Consequences

### Positive

- The reasons behind the design are in one place.
- Changed decisions stay visible. Example: the switch model changed in [0019](0019-kw4-endstop-switch.md) keeps [0010](0010-endstops-nc-x-left-y-rear.md) readable.

### Negative

- Retrospective ADRs can only state what the sources support. Some reasons are unknown.
- The index must be updated by hand.

## Related

- [README.md](README.md) (index and how to add an ADR)
- [template.md](template.md)
- [../design.md](../design.md)
