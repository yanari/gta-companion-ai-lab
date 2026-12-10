# Vision

> Living document. Created on 2026-12-08.

## In one sentence

A lab for learning when Artificial Intelligence solves a game problem better, and when it doesn't, always compared against a baseline.

## Why this lab exists

1. **Learn AI Engineering by building.** Understand how these systems work inside, not just how to call an API.
2. **Develop engineering judgment.** Know how to choose between AI and traditional methods by looking at accuracy, cost and latency.
3. **Build a portfolio.** Show the ability to research, measure, decide and document.

## Questions that guide the lab

- When does a VLM read an image better than traditional OCR?
- What are the limits of multimodal models?
- When can embeddings identify similar images?
- When does RAG really add value?
- When is an agent needed, and when does conventional code do better?
- How do you balance accuracy, cost and latency?

## Principles

1. **Question before technology.** Every experiment starts with a technical question and a hypothesis, never with "let's use X".
2. **There is always a baseline.** An AI result only means something compared with something else: a classical method, another model, a random guess.
3. **Measuring is mandatory.** Evaluation criteria are set before the experiment runs.
4. **A negative result is still a result.** "The VLM lost to OCR" is a valid finding and gets documented.
5. **Fundamentals before complexity.** Official SDKs before frameworks; numpy before a vector database; plain code before an agent.
6. **Small and verifiable.** Each experiment fits in a few work sessions.
7. **Understand before moving on.** A step only ends when I can explain and modify what was built.

## Relationship with GTA VI Companion

GTA VI Companion is an earlier project, with a classical vision pipeline already validated against the game. For the Lab it is:

- **a data source**: screenshots and observations, read without copying;
- **a baseline**: OCR with Apple Vision and minimap detection with OpenCV;
- **a source of problems**: limitations already documented, such as noisy player direction and the lack of a reference map.

The Lab doesn't continue that product, doesn't inherit its roadmap and doesn't depend on its decisions.

## Constraints

- MacBook Air M2 with 8 GB of RAM: large models run through an API; locally, only small models.
- No model training or fine-tuning, at least at first.
- Public repository: no game material, no credentials.

## How to tell it's working

- Every finished experiment has a document with question, hypothesis, metrics and findings.
- I can explain the glossary concepts in my own words.
- I can modify an experiment without help (for example, swap the model or the metric).
