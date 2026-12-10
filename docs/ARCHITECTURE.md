# Architecture

> Updated on 2026-12-08. The architecture is deliberately minimal and grows only when an experiment needs it.

## Overview

```
gta-companion-ai-lab/
├── README.md               introduction and setup
├── CLAUDE.md               standing instructions for Claude Code
├── pyproject.toml          Python project (uv): version, dependencies, pytest config
├── .python-version         pins Python 3.12 for uv
├── .env.example            required environment variables (no real values)
├── docs/
│   ├── VISION.md · ROADMAP.md · ARCHITECTURE.md · GLOSSARY.md
│   ├── decisions/          numbered ADRs
│   ├── experiments/        one document per experiment + TEMPLATE.md
│   ├── units/              learning units, one document per lesson
│   └── exercises/          exercise index + TEMPLATE.md; one document per started exercise
├── datasets/               text labels and manifests; never images
├── experiments/            one independent folder per experiment
├── exercises/              code for the practical challenges, one folder per challenge
└── tests/                  environment tests and, later, tests for shared code
```

## Experiments are independent

Each experiment lives in `experiments/<id>_<name>/`, for example `experiments/e01_banner_vlm/`. A folder contains:

- the experiment's scripts;
- its tests (`test_*.py`);
- `results/` with aggregated metrics (JSON or Markdown).

An experiment never imports code from another. If some code repeats across three experiments, it moves to `lab/`, a shared package that **doesn't exist yet** and will only be created at that point. Copy-pasting twice is cheaper than getting the abstraction wrong.

## AI integration

- We use the Gemini API on the free tier, with the official `google-genai` SDK, added in E01-A ([ADR 0004](decisions/0004-gemini-free-tier-as-first-provider.md)).
- The free tier has a requests-per-minute limit: scripts that process many images wait between calls.
- Each experiment keeps the model call in one small, explicit function, for example `ask_vlm(image, question) -> dict`. That way the model or provider can change without rewriting the rest.
- There is no multi-provider layer. It will only be created if an experiment actually compares providers.

## Data

```
GTA VI Companion (another repository, read-only)        AI Lab (this repository)
<GTA_COMPANION_DATA_DIR>/                               datasets/
├── observations/observations.jsonl  ──── read ────▶    ├── <golden-set>.jsonl   (labels, committed)
├── observations/images/*.png        ──── read ────▶    └── README.md
└── ...                                                  experiments/*/results/   (metrics, committed)
```

- The data path comes from the `GTA_COMPANION_DATA_DIR` variable. The code never uses a hard-coded path.
- Images are never copied here. Labels reference images by a path **relative** to `GTA_COMPANION_DATA_DIR`.
- The `.gitignore` blocks images across the whole repository, as an extra safeguard.
- The old project is never modified: no script writes files inside `GTA_COMPANION_DATA_DIR`.

## Configuration and secrets

- `.env` (outside git) holds `GEMINI_API_KEY` and `GTA_COMPANION_DATA_DIR`.
- `.env.example` (in git) documents the variables without real values.

## Tests

- `uv run pytest` runs the tests in `tests/`, `experiments/` and `exercises/`.
- Tests that call the real API or read the gameplay data will be marked to run separately. That keeps the default suite fast, free and able to run without the data. How to mark them will be decided in E01-A.

## Out of the architecture for now

Vector database, HTTP server, UI, Docker, CI and notebooks. Each one comes in only when an experiment shows the need, with an ADR.
