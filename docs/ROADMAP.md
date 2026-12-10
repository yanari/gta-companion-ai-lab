# Roadmap: learning path

> Updated on 2026-12-10. Status: **idea** · **planned** · **in progress** · **done** · **abandoned**.

## Path

Each step uses what the previous one taught. The order may change if an experiment shows a different need.

| # | Step | What to learn | Experiments |
|---|---|---|---|
| 1 | Fundamentals | modern Python, uv, pytest, API calls, structured output | E01-A |
| 2 | Context | how context reaches the model, tokens, context window, context engineering | U01-L1 |
| 3 | Evaluation | golden set, baseline, metrics (accuracy, latency, cost) | E01-B |
| 4 | Memory and retrieval | context vs memory, summarization, embeddings, RAG, persistent memory, as alternatives under investigation | U01-L2 |
| 5 | Vision | VLM vs classical Computer Vision, local model vs API | E01-B, E02 |
| 6 | Image embeddings and Vector Search | image embeddings, similarity, nearest neighbor, data leakage | E03 |
| 7 | Integrations and tools | tools/functions, connectors, plugins, authentication and permissions | U02-L1 (U02-C1) |
| 8 | Tool Calling and Single Agent | a model choosing and calling functions; the loop of an agent | U02-L2 |
| 9 | Multi-Agent Systems | when splitting work between agents is justified | U02-L3 |

Execution order: **E01-A → U01-L1 → E01-B → U01-L2 → E02/E03 → U02.** U01 was interleaved by [ADR 0002](decisions/0002-learning-units.md); U02 replaces the old steps 7 and 8 by [ADR 0003](decisions/0003-exercises-and-understanding-checks.md), with the integrations lesson (commit 4cc49b7) as its first lesson.

**Short prerequisites:** MX-01 and MX-04 (~45 min) before E01-A. The other exercises don't block experiments (see [Exercises](#exercises)).

**Out of scope for now:** model training and fine-tuning (the hardware can't handle it) and abstraction frameworks such as LangChain.

## Learning units

A unit has a conceptual part (explanations, examples and exercises, no code) before the experiments. Format defined in [ADR 0002](decisions/0002-learning-units.md).

### U01: Context and Memory in AI Systems (planned)

- **Goal:** understand how context and memory work in assistants and agents, what they solve, what they cost and where they fail.
- **Corpus:** the Lab's own documentation, plus synthetic text when more volume is needed. No data from other projects.
- **Lesson 1, Context Engineering** (planned, after E01-A): [units/U01-L1-context.md](units/U01-L1-context.md)
- **Lesson 2, Memory Engineering** (idea, after E01-B): investigate when summarization, persistent memory, embeddings and RAG solve a real problem and when they aren't needed. Document created only when the lesson starts.

### U02: Integrations, tools and agents (idea)

- **Goal:** understand how AI applications reach external services, when a model should act (call tools, decide steps) and when several agents are justified instead of one.
- **Prerequisites:** API calls (E01-A), evaluation (E01-B), context (U01-L1) and memory and shared context (U01-L2). L1 can start after E03.
- **Lesson 1, Integrations and tools** (planned, after E03): tell apart concepts that look the same but sit in different layers.
  - **Content:** tools/functions (operations the model can request), connectors (integrations/adapters that give access to services and data), plugins (integration packages or workflows; the meaning varies by platform) and how these pieces relate. Also separate the model's decision, the execution by the application and the external service's permissions/authorization.
  - **Practical exercise U02-C1:** use the GitHub connector as a case study to query a repository, identify which actions are reads or writes and map the path between the user's request, the available tool, the connector, the GitHub API and the result. Compare with a tool/function implemented directly by the application and with a plugin that packages a workflow.
  - **Central question:** what exactly does the model invoke, who executes the action and where do authentication, authorization and access limits live?
  - **Scope:** a conceptual and observation exercise first; don't build an integration of our own or grant extra permissions without need.
- **Lesson 2, Tool Calling and Single Agent** (idea): tool calling, the loop of an agent, when conventional code does better.
- **Lesson 3, Multi-Agent Systems** (idea): single-agent vs multi-agent; architecture patterns; orchestration, delegation and handoffs; communication and context sharing; specialized vs generalist agents; coordination, conflicts and failures; cost, latency and evaluation; when a multi-agent architecture is justified.
  - **Conceptual content guaranteed; implementation conditional** on an experimental justification.
  - **Case study:** the ChatGPT (tutor) + Claude Code (implementation) workflow. It is **not** treated upfront as a multi-agent architecture: the question is where it fits among collaboration between tools, individual agents and multi-agent systems.
  - **Candidate experiment:** the same problem (reviewing a Lab diff against the `CLAUDE.md` rules, with planted violations) solved by a single agent and by an orchestrator with specialist reviewers. Metrics: violations found, false alarms, tokens, latency and cost.
- Documents created only when each lesson starts.

## Exercises

Micro-exercises (`MX`, 10–30 min) and practical challenges (`DS`, 30–90 min) derived from real Lab difficulties. Cards and rules in [exercises/README.md](exercises/README.md).

| When | Exercises |
|---|---|
| Prerequisite for E01-A | MX-01, MX-04 |
| During E01-A | DS-01, DS-02, DS-03 |
| After E01-A | MX-05 |
| Before E01-B | MX-06, DS-04, DS-05 (the latter may be absorbed by E01-B) |
| After U01-L2, before E02 | MX-07 |
| After U01-L1 (evaluation track) | DS-06 |
| Independent track | MX-02, MX-03 |

## Experiments

### E01-A: First integration with a VLM (planned)

- **Question:** how does an image reach a multimodal model, and how do you interpret and validate the answer?
- **What to build:** a script that takes an image, sends it to a VLM through the Gemini API (free tier, [ADR 0004](decisions/0004-gemini-free-tier-as-first-provider.md)), asks a question and gets back structured, validated JSON.
- **Out of scope:** evaluation with a dataset.
- Document: [experiments/E01-banner-vlm.md](experiments/E01-banner-vlm.md)

### E01-B: VLM vs Apple Vision OCR (planned, after E01-A and U01-L1)

- **Question:** does a VLM read the street name on the banner better than traditional OCR?
- **What to build:** a golden set of about 50 hand-labeled images, a comparison with the Apple Vision baseline, a report with accuracy, latency and cost.
- Document: [experiments/E01-banner-vlm.md](experiments/E01-banner-vlm.md)

### E02: Visual interpretation of the game state (idea)

- **Question:** can a VLM tell the minimap from the pause map and estimate the camera direction?
- **Initial hypothesis:** the VLM gets the interface state right but the angle wrong. Fine spatial reasoning is a known weak spot of these models.
- **Also investigate:** a model via API vs a small local model (quantized, fitting in 8 GB).
- **Baseline:** the GTA VI Companion OpenCV detector (camera direction detected in 95.7% of frames).

### E03: Location recognition by similarity (idea)

- **Question:** can a street or region be recognized by the similarity between screenshots?
- **Concepts:** image embeddings, CLIP/SigLIP, cosine similarity, nearest neighbor, vector search, data leakage.
- **Core caution:** consecutive frames are almost identical. If the test set has frames from the same session as the training set, accuracy comes out inflated. The split must be by session or by stretch of road.
- **Starting point:** search with numpy; a vector database only if numpy isn't enough.

## Ideas for later (not prioritized)

- **Cascade:** classical CV answers first and the VLM is only called when confidence is low. Studies the trade-off between cost and accuracy.
- **Shared evaluation harness:** extract it into `lab/` when three experiments repeat the same evaluation code.
- **RAG over game data:** requires a corpus from legitimate sources. The 12 findings from the old project are too few for search to be an interesting problem. U01-L2 studies RAG first, with the Lab's documentation as the corpus.
