# 0001. Initial technology and organization

- Status: accepted (item 4 superseded by [ADR 0004](0004-gemini-free-tier-as-first-provider.md); item 11 superseded by [ADR 0005](0005-documentation-in-english.md))
- Date: 2026-12-08

## Context

The AI Lab starts from scratch, as a learning lab and public portfolio. It uses GTA VI Companion as its data source and baseline. The available machine is a MacBook Air M2 with 8 GB of RAM. The project owner comes from React/TypeScript/Flutter and is learning Python.

## Decisions

| # | Decision | Reason |
|---|---|---|
| 1 | **Python 3.12** | The AI ecosystem (PyTorch, transformers, MLX) tends to lag behind new versions. The machine's 3.14 could break installs in experiments E02/E03. |
| 2 | **uv** for the Python version, virtual environment and dependencies | One tool replaces pyenv + venv + pip, with a lockfile (`uv.lock`) that guarantees reproducible builds. It is the closest equivalent to `npm`/`pnpm`. |
| 3 | **pytest** for tests | The de facto standard in Python, with simple syntax (`assert`). |
| 4 | ~~**Anthropic API** as the first provider~~ (superseded by ADR 0004: Gemini API, free tier), through the official SDK | A single API reduces how much has to be learned at once. The call stays isolated in one function per experiment, which allows comparing other providers later. |
| 5 | **No abstraction frameworks** (LangChain, LlamaIndex etc.) | The goal is to understand what happens underneath. Frameworks can be evaluated later, in an experiment of their own. |
| 6 | **No multi-provider for now** | No experiment compares providers yet. |
| 7 | **One folder per experiment**, with no imports between them | Experiments stay readable on their own and can be abandoned without affecting the others. |
| 8 | **`lab/` is only created on the third repetition** of some code | Avoids premature abstraction. |
| 9 | **Data read through `GTA_COMPANION_DATA_DIR`**, without copying | The dataset already exists and is large. The images are Rockstar material and can't go into a public repository. |
| 10 | **Public repository** with code, docs, text labels and aggregated metrics; **no** game images, proprietary datasets or credentials | A visible portfolio without violating copyright. The `.gitignore` blocks images across the whole project. |
| 11 | ~~**Documentation in pt-BR**, technical terms in English~~ (superseded by ADR 0005: English) | Learning in the native language, with the field's vocabulary. |
| 12 | **No training or fine-tuning** at first; heavy models through an API, only small ones locally | 8 GB of RAM. |

## Alternatives considered

- **pip + venv**: works, but takes more steps and doesn't pin the Python version or create a lockfile by default.
- **Poetry**: slower and more complex than uv for a project that doesn't publish a package.
- **Jupyter notebooks as the main format**: good for exploring, bad for testing, reviewing in git and reproducing. They can be used occasionally, without being the base.
- **Copying a subset of the dataset here**: simpler to run, but duplicates data and risks committing game images.

## Consequences

- Anyone who clones the repository can't run the experiments with real data without the GTA VI Companion dataset. The default tests must run without that data.
- Public reports show metrics and descriptions, not game screenshots.
- Revisit item 1 when the libraries in use support a newer Python version.
- Revisit item 6 when an experiment compares providers.
