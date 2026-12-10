# Decisions (ADRs)

An ADR (Architecture Decision Record) records a technical decision: the context, what was decided, the alternatives and the consequences. It helps remember the *why* months later.

Rules:

- One file per decision: `NNNN-short-title.md`, numbered in sequence.
- An accepted ADR is never deleted. If the decision changes, a new ADR replaces the old one, and the old one gets the status "superseded by NNNN".

| # | Decision | Status |
|---|---|---|
| [0001](0001-technology-and-organization.md) | Initial technology and organization | accepted (item 4 superseded by 0004, item 11 by 0005) |
| [0002](0002-learning-units.md) | Learning units (`docs/units/`) and U01 in the roadmap | accepted |
| [0003](0003-exercises-and-understanding-checks.md) | Exercises (`docs/exercises/`, `exercises/`), understanding checks and U02 in the roadmap | accepted |
| [0004](0004-gemini-free-tier-as-first-provider.md) | Gemini API (free tier) as the first provider, instead of Anthropic | accepted |
| [0005](0005-documentation-in-english.md) | Documentation, file names and code in English | accepted |

## Template

```markdown
# NNNN. Title

- Status: proposed | accepted | superseded by NNNN
- Date: YYYY-MM-DD

## Context
Which problem or situation calls for a decision.

## Decision
What was decided.

## Alternatives considered
Options and why they weren't chosen.

## Consequences
What gets easier, what gets harder, when to revisit.
```
