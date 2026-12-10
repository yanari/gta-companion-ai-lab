# 0003. Exercises and understanding checks

- Status: accepted
- Date: 2026-12-08

## Context

Until now the Lab had two kinds of work: **experiments** (one question, one hypothesis, a baseline, metrics) and **units** (a conceptual part before experiments, ADR 0002).

There was no place for smaller learnings that come from real difficulties during development: installing and understanding `uv`, reviewing a diff before approving it, telling a commit from a push, understanding an authenticated HTTP request, testing code that calls a paid API without spending credits. Turning each of these topics into an experiment would be artificial, and leaving them unrecorded means the learning gets lost.

There was also no shared criterion for saying when something was **understood**, not just done.

## Decision

### 1. Exercises as a third kind of work

| Kind | Size | Question it answers | Where it lives |
|---|---|---|---|
| **Micro-exercise** (`MX-NN`) | 10–30 min | "do I understand this?" | `docs/exercises/` |
| **Practical challenge** (`DS-NN`) | 30–90 min | "can I do this, with a verifiable result?" | `docs/exercises/` + code in `exercises/` |
| **Experiment** (`ENN`, `UXX-CN`) | several sessions | "what does the data show?" | `docs/experiments/` + `experiments/` |
| **Unit** (`UXX-LY`) | several sessions | "how does this topic work?" | `docs/units/` |

- The exercise index lives in `docs/exercises/README.md`, with a short card for each one.
- The full document for each exercise (`docs/exercises/<ID>-<name>.md`, based on `docs/exercises/TEMPLATE.md`) is created **only when the exercise starts**.
- Challenge code lives in `exercises/<id>_<name>/`, for example `exercises/ds02_validator/`, with the tests next to it. Exercises don't import code from experiments, and experiments don't import code from exercises.
- An exercise never becomes an experiment for convenience. If an exercise reveals a question that needs data, it becomes a new experiment, with its own document.

### 2. Teaching rules for exercises

- Each exercise comes from an identified need and records its origin: **experience** (a difficulty actually faced), **gap** (knowledge an experiment will require) or **suggestion** (a new teaching idea).
- Each one has a **question to answer before starting** and a **"My answer"** field, filled in before any solution is shown.
- The solution is not handed over before the attempt.
- The document is **self-contained**: it can be used with another tool (for example, ChatGPT as a tutor) without depending on `CLAUDE.md`.
- The exercise must teach something reusable outside the Lab.
- Exercises don't delay experiments: only the ones marked as a **prerequisite** must come first.

### 3. Understanding check

Every exercise, lesson and experiment ends with four checks:

1. **Explain:** explain the result without looking at the material.
2. **Predict:** say what happens if something changes, before testing it.
3. **Modify:** change a part on my own (code, prompt, metric or argument).
4. **Defend:** justify the choice made against the main alternative.

They are applied **in proportion to the activity**. A conceptual micro-exercise can cover "modify" by rewriting an argument or a diagram, with no code. A check that doesn't apply is marked "not applicable", with the reason.

### 4. U02 in the roadmap

Steps 7 and 8 of the roadmap become unit **U02: Integrations, tools and agents**:

- **U02-L1:** Integrations and tools (tools, connectors, plugins; exercise U02-C1 with the GitHub connector). Added when merging with commit 4cc49b7.
- **U02-L2:** Tool Calling and Single Agent.
- **U02-L3:** Multi-Agent Systems.

The conceptual part of Multi-Agent is **guaranteed** in the path. The implementation is **conditional**: it only happens if a comparative experiment (single-agent vs multi-agent on the same problem) justifies it.

The ChatGPT + Claude Code workflow comes in as a **case study**, not as a ready-made example of multi-agent architecture. The question is precisely where it fits among three different things:

- collaboration between tools;
- individual agents;
- a formal multi-agent system.

## Alternatives considered

- **Turn the topics into experiments:** gives too much weight to small subjects and clutters the experiment roadmap.
- **Exercises inside the units:** would mix cross-cutting topics (git, environment, HTTP) with the unit's topic.
- **Exercises inside experiment folders:** would tie reusable learnings to one specific experiment.
- **Write all 12 exercise documents now:** documents written too early go stale before they are used. The index with short cards keeps the proposal without that cost.
- **The same understanding check for everything:** requiring code in conceptual exercises would be artificial. Hence the proportionality rule.

## Consequences

- pytest now also looks for tests in `exercises/` (`testpaths` in `pyproject.toml`).
- The experiment `TEMPLATE.md` gains the understanding check section. So does U01 Lesson 1.
- The exercise index has to be kept in step with the roadmap.
- DS-05 (metrics from made-up data) may be absorbed by E01-B if running it shows the two overlap. That decision is made at the start of E01-B.
- Revisit this decision if exercises start growing to the size of experiments, or if nobody looks at the index.
