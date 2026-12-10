# GTA Companion AI Lab

A learning lab for **AI Engineering** built on real video game problems, starting with GTA VI.

The lab's central question:

> **When does Artificial Intelligence solve a game problem better, and when does a traditional method (classical Computer Vision, OCR, rules) do better?**

Every experiment compares both approaches with numbers: accuracy, latency and cost.

> Unofficial fan project. Not affiliated with Rockstar Games or Take-Two. This repository contains no images, maps or other game material.

## What this project is (and isn't)

| It is | It isn't |
|---|---|
| A lab with small, measurable experiments | A product or assistant for players |
| A record of what was learned, negative results included | A collection of AI demos |
| A technical portfolio in AI Engineering | A reusable framework |

## Experiments

| ID | Question | Status |
|---|---|---|
| E01-A | How does an image reach a VLM, and how do you validate the JSON response? | planned |
| E01-B | Does a VLM read the street name better than Apple Vision OCR? | planned |
| E02 | Can a VLM tell the minimap from the pause map and estimate the camera direction? | idea |
| E03 | Can a street or region be recognized by similarity between screenshots? | idea |

Details are in [docs/ROADMAP.md](docs/ROADMAP.md) and [docs/experiments/](docs/experiments/).

## Learning units

A unit studies a topic through a conceptual part (explanations, examples and exercises) before the experiments.

| ID | Unit | Status |
|---|---|---|
| U01 | Context and Memory in AI Systems: [Lesson 1](docs/units/U01-L1-context.md) (Context Engineering) and Lesson 2 (Memory Engineering) | planned |
| U02 | Integrations and tools; Tool Calling and Single Agent; Multi-Agent Systems | idea |

Execution order: E01-A → U01-L1 → E01-B → U01-L2 → E02/E03 → U02.

## Exercises

Micro-exercises (10–30 min) and practical challenges (30–90 min) born from real difficulties while building the Lab: Python environment, git, HTTP, validation, tests and metrics. Index in [docs/exercises/](docs/exercises/README.md).

## Documentation

- [docs/VISION.md](docs/VISION.md): vision, goals and principles
- [docs/ROADMAP.md](docs/ROADMAP.md): learning path and experiments
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): how code and data are organized
- [docs/GLOSSARY.md](docs/GLOSSARY.md): glossary of the concepts learned
- [docs/decisions/](docs/decisions/): technical decisions (ADRs)
- [docs/experiments/](docs/experiments/): one document per experiment
- [docs/units/](docs/units/): learning units, one document per lesson
- [docs/exercises/](docs/exercises/README.md): micro-exercises and practical challenges

## Setting up the environment

Requirements: macOS or Linux, with [uv](https://docs.astral.sh/uv/) installed.

```bash
# 1. Install uv (once per machine)
brew install uv

# 2. Create the environment: uv downloads Python 3.12 if missing and installs the dependencies
uv sync

# 3. Set the environment variables
cp .env.example .env
# edit .env: API key and path to the data

# 4. Check that everything works
uv run pytest
```

## Data

Gameplay data (screenshots and observations) **is not in this repository**. It belongs to the GTA VI Companion project and is read, never copied, from the path set in `GTA_COMPANION_DATA_DIR`. This repository holds only code, documentation, text labels and aggregated results (metrics). See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md#data).

## License

[MIT](LICENSE) for the code and documentation in this repository. The license covers no Rockstar Games material, and none is included here.
