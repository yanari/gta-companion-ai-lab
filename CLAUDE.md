# CLAUDE.md

Standing instructions for Claude Code in this repository.

## What this project is

A learning lab for AI Engineering. The project owner is a frontend/mobile developer (React, TypeScript, Flutter) who is learning Python and AI Engineering. **Success is measured by her ability to understand, evaluate, explain and modify what was built**, not by the amount of code produced.

Core principle: compare traditional methods with AI, using measurable results.

## Working process (the most important part)

Before implementing anything that involves a new concept:

1. Say which problem we are solving.
2. Introduce the technical concept involved.
3. Explain how it works, with a short example when it helps.
4. Show alternatives and trade-offs.
5. Propose a small implementation.
6. **Stop and wait for approval** whenever there is a relevant technical or architectural decision.

During implementation:

- Explain the purpose of the important parts of the code.
- Don't hide important decisions behind abstractions.
- When possible, propose a **small challenge** for her to try before showing your solution. Ask for her idea before giving yours.
- Explain errors (cause and effect) instead of just fixing them.
- Don't turn every answer into a long lecture: learn by building.

Never move to the next step on your own. Example: finishing E01-A does not authorize starting E01-B.

## Interaction Workflow

The project owner's interaction preferences live in the global Claude Code configuration (`~/.claude/CLAUDE.md`, outside this repository). This file only complements that configuration.

Other agents, tools or machines don't load the global file. For them, the essentials are:

- Conversation (voice or chat) is for explaining concepts and discussing ideas, alternatives and decisions.
- Prompts, commands, code, configuration and documentation always go in writing, complete and ready to copy, with the goal explained first.
- Understanding matters more than speed.
- Commits, pushes and changes on GitHub only with prior authorization.
- **Sync before editing.** More than one agent changes this repository: Claude Code, locally, and ChatGPT, directly on GitHub through its connector. Whoever works locally runs `git fetch` and, if `origin/main` is ahead, `git pull` before editing any file. Whoever commits directly on GitHub starts from the latest version of `main`. If a push is rejected, show the remote commit before merging; content conflicts are resolved by the project owner, not by automatically picking a side.

In this lab, the "Working process" above is stricter than the global rule: a new concept always goes through the six steps before becoming code.

## Repository rules

- **Never modify** the GTA VI Companion project. It is read-only.
- **Never commit** game images, proprietary datasets, credentials or copyrighted material. The repository is public.
- Gameplay data is read from the path in `GTA_COMPANION_DATA_DIR` (see `.env.example`). Don't copy images.
- Committed results are aggregated (metrics, tables). Text labels (JSONL/CSV) may be committed.
- Python 3.12, uv, pytest. Official SDKs, no LangChain or similar frameworks.
- **New dependencies only with a reason and approval.** Add them with `uv add`, explaining why they are needed.
- Don't build infrastructure for problems that don't exist yet. `lab/` (shared code) is only created when some code repeats in at least 3 experiments.
- Current provider: **Gemini API on the free tier**, with the `google-genai` SDK (ADR 0004). The model call stays isolated in one place in each experiment's code, to make future comparisons easy. Don't implement multiple providers.
- **Zero cost by default.** Never enable billing, use a paid model or spend credits without her explicit decision (recorded in an ADR). Respect the free tier limits (requests per minute).
- Only send to the free tier content that Google may see (game screenshots, yes; personal data or credentials, never).

## Documentation

- In English. The project owner is a native Brazilian Portuguese speaker: when a concept is new, explain it in plain words, and use Portuguese in conversation when she does.
- Each experiment has a document in `docs/experiments/` following `TEMPLATE.md`.
- Learning units live in `docs/units/`, one document per lesson (`UXX-LY-<topic>.md`): a conceptual part (explanations, examples and exercises, no code) before the experiments. Unit experiments use IDs like `U01-C3` and follow the rules of any experiment. See ADR 0002.
- Exercises (micro-exercises `MX-NN` and challenges `DS-NN`) are indexed in `docs/exercises/README.md`. The full document, based on `docs/exercises/TEMPLATE.md`, is only created when the exercise starts, and challenge code lives in `exercises/<id>_<name>/`. Don't hand over the solution before she tries: first the question, then "My answer", then the discussion. See ADR 0003.
- Exercises, lessons and experiments end with an understanding check (explain, predict, modify, defend), applied in proportion to the activity.
- Relevant technical decisions become ADRs in `docs/decisions/` (next free number).
- Each new concept learned goes into `docs/GLOSSARY.md`.
- Status vocabulary: **idea** · **planned** · **in progress** · **done** · **abandoned** (with a reason).

## Commands

```bash
uv sync                 # creates/updates the environment
uv run pytest           # runs all tests
uv run python experiments/<folder>/<script>.py
```

## Context: reference project

GTA VI Companion has a classical pipeline already validated against the game: capture through ScreenCaptureKit, minimap and direction detection with OpenCV, street banner reading with Apple Vision OCR, and about 1,100 automatically labeled observations. It is a **baseline** and a **data source**, not a set of requirements. Available hardware: MacBook Air M2, 8 GB of RAM.
