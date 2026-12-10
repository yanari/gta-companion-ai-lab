# 0002. Learning units

- Status: accepted
- Date: 2026-12-08

## Context

Until now the Lab had a single kind of working document: the experiment (`docs/experiments/`), which starts from a question and compares AI with a traditional method.

The unit **Context and Memory in AI Systems** calls for something else: a conceptual base (how context works, why memory exists, when RAG makes sense) **before** the experiments. The experiment template was built to answer a single question and has no place for explanations, examples and comprehension exercises.

The unit also brings forward topics the roadmap had left for later: RAG (step 5) and Memory (step 7, "only if needed").

## Decision

1. **A new kind of document: the learning unit**, in `docs/units/`. Each unit has an ID (`U01`, `U02`…) and is split into lessons. Each lesson has its own document: `docs/units/UXX-LY-<topic>.md`.
2. **Each lesson has two parts, in this order:**
   - **A standalone conceptual part:** explanations, examples and comprehension exercises, no code. It has to make sense even if no experiment is run.
   - **Planned experiments:** hypotheses raised by the conceptual part, each with a baseline and a metric.
3. **A unit's experiments follow the rules of any experiment:**
   - an ID tied to the lesson, for example `U01-C3`;
   - its own document in `docs/experiments/`, following `TEMPLATE.md`, created only when the experiment is about to start;
   - code in `experiments/<id>_<name>/`, for example `experiments/u01_c3_needle/`.
4. **Unit U01 is interleaved in the roadmap:** E01-A → U01-L1 → E01-B → U01-L2 → E02/E03.
5. **U01 corpus:** the Lab's own documentation, plus synthetic texts written for the experiment when needed. U01 doesn't depend on GTA VI Companion data or on other projects.
6. **An investigative approach in Lesson 2:** embeddings, RAG and persistent memory are studied as possible answers to specific problems. Implementing any of them is not a goal in itself. The result "we don't need this here" is valid.

## Alternatives considered

- **Treat everything as experiments (E04, E05…) with the current `TEMPLATE.md`:** creates no new kind of document, but mixes theory with results and makes the conceptual part depend on code.
- **A single document per unit:** simpler, but one document with both lessons would be too long to review and to track each lesson's status.
- **Do the unit after E03:** embeddings would already be learned, but context is the base of any prompt, E01-B's included, and would come too late.
- **Do the unit before E01-A:** the experiments need an API call, which is exactly what E01-A teaches.
- **Use GTA VI Companion observations as the corpus:** they would give volume for long contexts, but would create a dependency on another project in a unit about general concepts.

## Consequences

- The roadmap gains two new steps, and E01-B now comes after Lesson 1. The scope of the existing experiments doesn't change.
- The Lab's documentation has about 4,300 words (estimate: ~6k tokens). Experiments that need larger contexts will add synthetic text to the corpus, and that limitation is recorded in each one.
- Embeddings will need a new dependency (a third-party API or a local model). The choice is left to Lesson 2, with its own ADR, and only if an experiment shows it is needed.
- `README.md`, `docs/ARCHITECTURE.md` and `CLAUDE.md` now mention `docs/units/` and the rules of this ADR.
- Revisit this decision if a second unit doesn't fit the "conceptual part + experiments" format.
