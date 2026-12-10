# 1. Record architecture decisions

- Status: Accepted
- Date: 2026-12-10

## Context

The plotter design has many decisions that depend on each other: belt layout, frame size, rails, controller, fasteners. The reasons are easy to lose. In the first repository they were spread over a README, a bill of materials and commit messages. Nothing has been built yet, so the notes are the only record of why the design looks the way it does.

## Decision

We record significant decisions as lightweight Architecture Decision Records (ADRs), in the style of Michael Nygard.

- ADRs live in `docs/adr/`, one file per decision, named `NNNN-kebab-title.md`.
- Numbers are four digits, assigned in order, never reused.
- Each file follows [template.md](template.md): Status, Date, Context, Decision, Alternatives considered, Consequences, Related.
- Allowed statuses: `Accepted`, `Superseded by [NNNN](...)`, `Accepted, amended by [NNNN](...)`.
- A superseded ADR is kept and not edited except for its status line. The new ADR explains the change.
- The index is [README.md](README.md). It lists every ADR with title and status.

ADRs 0002 to 0022 were written retrospectively on 2026-12-10 from the design notes of the first repository (README, bill of materials, wiring and commissioning notes, and the commit history). They are dated with the day they were recorded, not the day the decision was made. Where the original reason was never written down, the ADR says so.

## Alternatives considered

- Keep decisions only in the design documents: Not documented at the time. The design documents describe the current state, not what it replaced.
- Rely on the git history: commit messages list what changed, rarely why.

## Consequences

### Positive

- The reasons behind the design are in one place.
- Changed decisions stay visible. Example: the controller change in [0011](0011-pimoroni-yukon.md) keeps [0010](0010-dlc32-fluidnc.md) readable.

### Negative

- Retrospective ADRs can only state what the sources support. Some reasons are unknown.
- The index must be updated by hand.

## Related

- [README.md](README.md) (index and how to add an ADR)
- [template.md](template.md)
- [../design.md](../design.md)
