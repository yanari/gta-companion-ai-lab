# Exercises

Smaller learnings that come from real difficulties while building the Lab or from what the experiments need. Rules and format in [ADR 0003](../decisions/0003-exercises-and-understanding-checks.md).

- **Micro-exercise (`MX`)**: 10–30 min, "do I understand this?".
- **Practical challenge (`DS`)**: 30–90 min, verifiable result. Code in `exercises/<id>_<name>/`.

Each exercise's full document is created from [TEMPLATE.md](TEMPLATE.md) **only when the exercise starts**. Until then, the short card below is enough.

**Origin:** **experience** = a difficulty faced in the Lab · **gap** = knowledge an experiment will require · **suggestion** = a new teaching idea.

## Index

| ID | Title | Diff. · time | When | Origin | Status |
|---|---|---|---|---|---|
| [MX-01](MX-01-pyproject-uvlock-venv.md) | `pyproject.toml`, `uv.lock` and `.venv`: who does what | easy · 20 min | **prerequisite for E01-A** | experience | in progress |
| MX-02 | Where each change lives: working tree, commit, push and permissions | easy · 20 min | independent track | experience | planned |
| MX-03 | Reviewing a real diff before approving it | medium · 25 min | independent track | experience | planned |
| MX-04 | Anatomy of an authenticated request | medium · 25 min | **prerequisite for E01-A** | gap | planned |
| MX-05 | Reading my own code and my own errors | medium · 30 min | after E01-A | gap | planned |
| MX-06 | Same question, five answers: reproducibility | easy · 20 min | before E01-B | suggestion | planned |
| MX-07 | From a vague question to a testable hypothesis | medium · 30 min | after U01-L2, before E02 | experience | planned |
| DS-01 | The same call via `curl` and via the SDK | medium · 45 min | during E01-A | gap | planned |
| DS-02 | Structured response validator, with tests | medium · 60–90 min | during E01-A | gap | planned |
| DS-03 | Testing without spending credits | hard · 60 min | during E01-A | gap | planned |
| DS-04 | Normalizing street names | medium · 45–60 min | before E01-B | gap | planned |
| DS-05 | Metrics from made-up results | medium · 60 min | before E01-B | gap | planned |
| DS-06 | When does AI get it wrong? Ambiguity and spatial grounding | medium · 60–90 min | after U01-L1 | experience | planned |

Only **MX-01** and **MX-04** (~45 min) must come before E01-A. The others don't block experiments.

## Short cards

### MX-01: `pyproject.toml`, `uv.lock` and `.venv`: who does what

- **Motivation:** the project wouldn't run because `uv` wasn't installed, and it took understanding installation, dependency syncing and running tests.
- **Goal:** explain each file's role, comparing with `package.json`, `package-lock.json` and `node_modules`.
- **Question first:** "If `uv.lock` didn't exist, what could turn out differently on someone else's machine?"
- **Task:** predict what happens when deleting `.venv/` and running `uv sync`, then check. Explain in your own words the alternatives in ADR 0001 (`pip`, `venv`, Poetry).
- **Done when:** the prediction was recorded before the test and the difference between declaring and locking a dependency is explained.

### MX-02: Where each change lives

- **Motivation:** questions about how the local environment relates to the remote repository, and how Claude Code interacts with the repository and with GitHub permissions.
- **Goal:** draw the path of a change: working tree → staging → local commit → push → GitHub. Mark where each authorization rule in `CLAUDE.md` applies.
- **Question first:** "Claude Code made a commit. Can anyone on GitHub see that change yet?"
- **Task:** follow a real Lab commit between commit and push, with `git status -sb`. Investigate a hypothesis from the history: commit `7e0e03f` has a different author name from the others. Why can two commits in the same project have different authors?
- **Done when:** the diagram shows the four states and the authorization rules, and the hypothesis was confirmed or ruled out.

### MX-03: Reviewing a real diff before approving it

- **Motivation:** changes had to be reviewed before being approved.
- **Goal:** read a `git diff` and assess the impact and risk of each change.
- **Question first:** "What questions do you ask a diff before approving it?"
- **Task:** read `git show d5ff226 -- CLAUDE.md`. What future Claude Code behavior does that line change? What risk does it bring? Build your own list of review questions.
- **Done when:** there is a list of review questions of your own, applied to that diff.

### MX-04: Anatomy of an authenticated request

- **Motivation:** E01-A makes the first call to an AI API, and HTTP, authentication and errors haven't been studied yet.
- **Goal:** recognize method, URL, headers, body, status and error body in a Gemini API call (`generateContent`).
- **Question first:** "What is the difference between a 401 error and a 429, and which one is worth retrying?" Check the codes in the official documentation.
- **Task:** analyze a request and a response written on paper and find the planted error. Explain why the API key lives in `.env`, why `.env` is in `.gitignore` and what to do if a key leaks.
- **Done when:** the planted error was found and the explanation about the key is written down.

### MX-05: Reading my own code and my own errors

- **Motivation:** the move from TypeScript to Python and the need to debug on my own.
- **Goal:** read Python code and tracebacks with confidence.
- **Question first:** "What is the Python equivalent of `undefined`, of `try/catch` and of an object literal?"
- **Task:** explain the E01-A script line by line. Break the script on purpose (invalid key, missing field) and read the traceback from the bottom up.
- **Done when:** each error caused was predicted before running and explained afterwards.

### MX-06: Same question, five answers

- **Motivation:** no Lab document covers non-determinism, and it affects every comparison between prompts and models.
- **Goal:** understand why the same call can give different answers and what to record for a result to be reproducible.
- **Question first:** "If the answer changes on every call, how do you compare two prompts fairly?"
- **Task:** send the same prompt 5 times, compare the answers and build a list of what must be recorded (model, date, parameters, prompt).
- **Done when:** the recording list is ready and was applied to the E01-B document.

### MX-07: From a vague question to a testable hypothesis

- **Motivation:** difficulty defining the problem, hypothesis, metric and scope of an experiment.
- **Goal:** turn a vague question into an experiment that can fail.
- **Question first:** "Which result would prove your hypothesis wrong?"
- **Task:** rewrite "is the VLM good at maps?" in the `docs/experiments/TEMPLATE.md` format, using E02 as material.
- **Done when:** sections 1, 2 and 4 of E02 have a proposal of your own, with the success criterion defined before running.

### DS-01: The same call via `curl` and via the SDK

- **Motivation:** understand what happens under an SDK and compare a direct HTTP call with using the SDK.
- **Goal:** know what the SDK does for you (authentication, serialization, retries, types, errors).
- **Question first:** "What do you expect the SDK to do that `curl` doesn't?"
- **Task:** make the same text call with `curl` (no new dependency) and with the E01-A SDK.
- **Done when:** the "what the SDK hides" table is filled in and compared with your prediction.

### DS-02: Structured response validator, with tests

- **Motivation:** an open decision in E01-A: "how to validate the JSON (by hand or with a library)".
- **Goal:** validate data coming from outside the program and handle errors explicitly.
- **Question first:** "What wrong shapes can the model's answer take, even when you ask for JSON?"
- **Task:** write a pure function that validates the dict returned by the model, and tests for malformed cases. Decide between hand-written validation and a library (a new dependency only with approval) and write the ADR for that decision.
- **Done when:** the tests pass and you wrote the ADR.

### DS-03: Testing without spending credits

- **Motivation:** an open decision in E01-A and in `ARCHITECTURE.md`: how to test without calling the real API.
- **Goal:** isolate external dependencies to test the logic in a fast, free and repeatable way.
- **Question first:** "Which part of E01-A depends on the API, and which part is your own logic that can be tested alone?"
- **Task:** isolate the model call in a function, create a *fake* (a version that returns fixed answers) for the tests and mark the tests that call the real API separately.
- **Done when:** `uv run pytest` runs with no network and no key, and the real tests only run when asked for.

### DS-04: Normalizing street names

- **Motivation:** an open decision in E01-B: "how to compare names (exact or normalized)".
- **Goal:** define and test text comparison rules, knowing what each rule accepts and what it hides.
- **Question first:** "Which differences between two names do you consider an error, and which do you consider equivalent?"
- **Task:** write `normalize(name) -> str` covering accents, case, spaces and abbreviations ("St." vs "Street"), with tests for edge cases.
- **Done when:** each rule has a test and a reason.

### DS-05: Metrics from made-up results

- **Motivation:** E01-B requires defining metrics before running, and reading JSONL and computing metrics haven't been practiced yet.
- **Goal:** compute accuracy, abstention rate, latency (p50 and p95) and cost from a results file.
- **Question first:** "If the model answers 'no banner' when it isn't sure, does that count as right, wrong or something else?"
- **Task:** read a JSONL of made-up results and compute the metrics.
- **Done when:** a case computed by hand matches the code's result.
- **Note:** may be absorbed by E01-B if running it shows the two overlap. The decision is made at the start of E01-B.

### DS-06: When does AI get it wrong? Ambiguity and spatial grounding

- **Motivation:** a location instruction in the game mentioned the Belleville identification sign. The phrase was read as if it could mean a directional sign, which changed how the route was understood. The episode raises the hypothesis that a wrong first reading of an object or term can contaminate later spatial reasoning.
- **Goal:** investigate how different LLMs interpret instructions with linguistic ambiguity and visual references, whether they tell evidence from assumption and whether they recognize when they need to ask for clarification.
- **Question first:** "Is the model identifying what the source actually shows and says, or filling the gaps with a plausible story?"
- **Task:** give the same images and instructions, without revealing the user's interpretation, to Gemini, GPT and Claude in separate conversations. Ask each model to explain the route, point out possible ambiguities and separate observations from inferences. Compare the answers and, when possible, check the spatial reference in the game.
- **Evaluation criteria:** identifying the sign as the Belleville identification sign (and not assuming it is directional); recognizing ambiguities; unsupported assumptions; asking for clarification; consistency between evidence and conclusion. Separate what is supported by the text, by the images and by the game environment.
- **Concepts:** ambiguity resolution, premature disambiguation, ambiguity collapse, visual grounding, spatial reasoning and uncertainty calibration.
- **Done when:** there is a reproducible comparison of the three models, with prompts and conditions recorded, evidence separated from inferences and an analysis of errors and uncertainty. No model is automatically treated as ground truth.
