# U01-L1: Context Engineering, how context works

- Unit: U01, Context and Memory in AI Systems
- Status: planned
- Prerequisite: E01-A done (knowing how to make a Gemini API call)
- Estimate: conceptual part in 2 sessions of ~1h30; experiments in 2 to 3 sessions
- Dates: start — · end —
- Format: [ADR 0002](../decisions/0002-learning-units.md)

## How to use this document

**Part A** is conceptual and has no code. Each module brings an explanation, an example and comprehension exercises. Answer the exercises in writing, in your own words, **before** looking at any answer. They are discussed in the session, with no answer key here.

**Part B** lists experiments that test the hypotheses raised in Part A. They only start once Part A is understood. Each one gets its own document in `docs/experiments/` when it is about to start.

## Lesson goals

By the end, you should be able to:

1. Explain why the model keeps nothing between calls and who actually maintains the conversation.
2. Separate the context layers of a real request: what is system, what is application and what is user.
3. Tell **available** context (what was sent) from **used** context (what influenced the answer).
4. Recognize context pollution and explain why more information can make the answer worse.
5. Explain why the size of the context window guarantees neither understanding nor retrieval in long contexts.

---

## Part A: concepts

### A1. The model remembers nothing

**Explanation.** An API call is *stateless*: the model receives a request, generates an answer and forgets everything. There is no "session" stored on the server. When a chat seems to remember the previous message, it is because **the application resent** that message.

A request has two parts. The names change from provider to provider, but the idea is the same:

| Part | Gemini API (used in the Lab) | Anthropic API |
|---|---|---|
| General instructions, outside the conversation | `system_instruction` | `system` |
| List of turns | `contents` | `messages` |
| Role of whoever asks | `user` | `user` |
| Role of the model (what it answered before) | `model` | `assistant` |

In the examples below, `system` and `assistant` are used as generic names.

**Example.** A three-turn conversation, as the model sees it on the third turn:

```
system:    "You are an assistant for an open-world game."
user:      "What is the main street by the beach?"
assistant: "Ocean Drive."
user:      "And which one runs parallel to it?"
```

The model only understands "it" because the earlier turns are in the request. If the application sent only the last message, "it" would have no reference.

Practical consequence: on each turn, the request carries the whole history again. The cost of a conversation grows with every turn, even if the new messages are short.

**Comprehension exercises**

1. If the model remembers nothing, where is the history of a chat like Claude.ai stored? Who decides what gets resent?
2. A conversation has 10 turns, each message with about 100 tokens. Roughly how many input tokens does the 10th request send? And the sum of the 10 requests?
3. The application can rewrite the history before resending it, for example swapping the `assistant` answer for another one. Can the model tell? What uses (good and bad) does that allow?

### A2. Tokens and the context window

**Explanation.** The model doesn't read letters or words: it reads **tokens**, pieces of text defined by a *tokenizer*. Common words usually become one token; rare words, proper names and non-English text usually become several. Images also become tokens.

The **context window** is the maximum number of tokens that fit in a request: input (system + messages) **plus** the output the model will generate. Anything outside the window doesn't exist for the model.

Tokens are also the unit of **cost** and **latency**: you pay per input token and per output token (output is more expensive), and more input means more time until the first word of the answer.

Limits and prices change by model and over time. Always check the official documentation and measure instead of assuming. The API offers a way to **count tokens before sending**, which we'll use in C1.

**Example (illustrative; the real split depends on the tokenizer).** "Ocean Drive" might become 2 tokens; the Portuguese "Avenida Beira-Mar" might become 5 or 6. The same information in different languages has different costs.

**Comprehension exercises**

1. Why does the context window include the output, not just the input? What happens if the input takes up almost the whole window?
2. You need to cut an assistant's cost. Name two parts of the request you would measure first, and why.
3. Write a sentence that, by your intuition, spends many tokens for little meaning. We'll check it in C1.

### A3. Context layers: system, application and user

**Explanation.** "Context" is not a single block. In a real application, it is assembled in layers, each with a different owner and a different pace of change:

| Layer | Who defines it | Changes when | Examples |
|---|---|---|---|
| **System context** | whoever builds the product | rarely, with each version | the assistant's identity, rules, answer format, available tools |
| **Application context** | the application's code, on each request | on each call | conversation history, retrieved documents, tool results, user state, current date |
| **User message** | whoever uses it | on each turn | the current question |

The distinction matters because each layer has its own problems:

- the system context has to be stable and short, because it goes into **every** request;
- the application context is where the engineering lives: **what** to fetch, **how much** to include, **in which order**;
- the user message is the only part you don't control, and it may even try to contradict the others (*prompt injection*).

**A real example: Claude Code in this session.** When you talk to Claude Code in this repository, the request holds, among other things:

- **system:** Claude Code's own instructions and the tool descriptions;
- **application:** your `~/.claude/CLAUDE.md`, the project's `CLAUDE.md`, the memory index (`MEMORY.md`), the `git status`, today's date and the files read during the conversation;
- **user:** the message you typed.

This repository's `CLAUDE.md` is a piece of context that **you** wrote and that the application injects into every conversation.

**Comprehension exercises**

1. In a companion for an open-world game, classify as system, application or user: (a) "answer in Portuguese"; (b) the street the player is on right now; (c) "where is the nearest gun shop?"; (d) the list of missions already completed.
2. Why is it risky to put user data (for example, their name) in the system context instead of the application context?
3. If `CLAUDE.md` had 5,000 tokens, what would that do to each message you send?

### A4. How context shapes the answer

**Explanation.** The model generates the answer token by token, always from **everything** in the context. Changing the context changes the distribution of likely answers. Four main levers:

- **Instructions:** what to do and how to answer ("answer in JSON", "be brief").
- **Examples (*few-shot*):** showing 2 or 3 question-and-answer pairs usually works better than describing the format in words.
- **Order:** what comes near the end (near the question) tends to weigh differently from what comes at the start.
- **Conflict:** when two instructions contradict each other, the result becomes unpredictable. The model doesn't warn you; it picks.

**Example.** The same question, "which street is it?", gets different answers with these system prompts:

- none: an explanatory sentence;
- "Answer with the street name only": `Ocean Drive`;
- "Answer with the street name only" + a JSON example: `{"street": "Ocean Drive"}`.

**Comprehension exercises**

1. Why does a concrete example usually work better than a description of the format? Think about how you learn a new API: from the spec or from a snippet?
2. The system prompt says "answer in Portuguese", and the user writes in English asking to "answer in English". What do you expect to happen? How would you find out for sure?
3. Give an example of two instructions that **look** compatible but conflict in a specific case.

### A5. Available context vs used context

**Explanation.** Being in the context doesn't mean being used. **Available** context is everything that was sent; **used** context is the part that actually influenced the answer. The two can be very different.

A simplified intuition of the mechanism: in *self-attention*, each token, while being processed, spreads "weight" across the other tokens in the context. That weight is limited and gets shared: the more tokens compete, the less is left for each one. A piece of information can be present and still get little weight. The math of attention comes later; for now, the idea of **weight shared among candidates** is enough.

How to observe the used context, since internal weights can't be seen through an API:

- **Ablation:** remove a piece and see whether the answer changes. If it doesn't, that piece probably wasn't used (or was redundant).
- **Ask for a citation:** ask the model to point to the passage that supports the answer. It helps, but it isn't proof: the model may cite a passage it didn't really use.
- **Plant information:** put in a fact that only exists in the context and see whether the answer depends on it.

**Example.** You send 10 documents and ask something only document 7 answers. The answer is correct. That doesn't prove the model read document 7: it may have answered from what it learned in training. To find out, run it again **without** document 7.

**Comprehension exercises**

1. Why doesn't "the answer is right" prove the model used the document sent? How does ablation solve that?
2. The model cited passage X as its source. What simple experiment would show whether it really used X?
3. With the "shared weight" intuition, what do you expect to happen to an important fact if you triple the text around it?

### A6. Context pollution: when too much information gets in the way

**Explanation.** *Context pollution* is the presence of information that doesn't help and gets in the way. The most common kinds:

- **Irrelevant:** text unrelated to the question. It spends tokens and dilutes the weight of what matters.
- **Distractor:** text **similar** to the right answer, but wrong. It is the worst kind, because it competes directly with the correct information.
- **Outdated or contradictory:** two versions of the same fact, for example "status: planned" in one passage and "status: done" in another.
- **Accumulated noise:** in a long conversation, wrong attempts, error messages and abandoned paths stay in the history and keep having an influence.

The key question of context engineering isn't "what can I include?", but "what do I **need** to include?".

**Example.** An assistant answers "what is the status of E01-A?" using the Lab's documentation. If the context has the current `ROADMAP.md` and an old copy of it, the model may answer with either version, and with the same confidence.

**Comprehension exercises**

1. Classify as irrelevant, distractor or outdated: (a) the project's MIT license, in a question about E02; (b) the E02 description in a question about E03; (c) an old version of the roadmap.
2. Why is a distractor usually worse than irrelevant text of the same size?
3. In a long debugging conversation with an assistant, what kind of pollution builds up? What would you do to clean the context without losing what matters?

### A7. Context window vs real capacity

**Explanation.** The size of the context window says **how much fits**, not **how much is used well**. Three known phenomena:

- **Lost in the middle:** in several models, information at the start or end of the context is retrieved better than information in the middle (Liu et al., 2023, "Lost in the Middle"). Newer models have improved, but the effect has to be measured, not assumed.
- **Context rot:** a term used in the field for the drop in quality as the context grows, even well below the window's limit.
- **The task matters:** finding a literal sentence (*needle in a haystack*) is the easiest task. Tasks that require combining scattered information (*multi-hop*), comparing or counting degrade much earlier.

That is why a model that "accepts" a huge context doesn't replace the step of **selecting** what goes in. That is where the techniques of Lesson 2 come from.

**Example.** "Which file has the rule about game images?" is a literal search: the sentence exists in the text. "Which Lab rules would be broken if a script copied screenshots into `datasets/`?" requires combining passages from three different files. The second tends to fail first as the context grows.

**Comprehension exercises**

1. Why doesn't a *needle in a haystack* test with 100% accuracy guarantee the model does well in long contexts?
2. If position matters, where would you put the most important information in a long request? And the question?
3. A deterministic filter (for example, searching for a word with `grep`) finds the literal sentence with 100% accuracy and zero cost. For what kind of question does it stop working, so that the model becomes necessary?

### A8. Context engineering: putting it all together

**Explanation.** *Context engineering* is the discipline of deciding, on each request, **what** goes into the context, **in which order**, **in which format** and **what stays out**. *Prompt engineering* takes care of how instructions are worded; context engineering takes care of the whole assembly: instructions, data, history and tool results.

Techniques that appear in this lesson and the next:

- **Selection:** include only what is relevant (filters, search, retrieval).
- **Ordering:** stable instructions at the start, data in the middle, question at the end.
- **Formatting:** delimit parts with clear markers (for example, XML tags) so the model knows where each one starts and ends.
- **Compression:** summarize what is long and has already been processed (Lesson 2).
- **Caching (*prompt caching*):** reuse a prefix repeated across requests, which cuts cost and latency. It works best when the stable part comes first, which reinforces the ordering.

**Real applications**

- **Code copilots:** choose which open files and project snippets go into the context.
- **Claude Code:** `CLAUDE.md`, memory and automatic compaction of long conversations.
- **Document assistants:** decide which passages of a PDF to send for each question.

**Comprehension exercises**

1. Sketch (in text) the ideal request for a game companion that answers "where am I and what's nearby?". Mark each part as system, application or user and justify the order.
2. Which technique on the list solves each problem in modules A6 and A7?
3. Why do prompt caching and the "stable first" ordering reinforce each other?

---

## Part B: planned experiments

Each experiment tests a hypothesis from Part A and compares it with a baseline. The detailed design (sizes, number of repetitions, success criterion) is defined in the experiment's document, **before** running.

**Corpus:** the Lab's own documentation (`docs/`, `README.md`, `CLAUDE.md`), with about 4,300 words (estimate: ~6k tokens), plus synthetic text when more volume is needed. No data from other projects.

| ID | Question | Modules | Baseline | Metric |
|---|---|---|---|---|
| U01-C1 | How does the cost of a conversation grow with each turn? | A1, A2 | — (observation) | input tokens per turn and accumulated over a 20-turn conversation, using the API's token count |
| U01-C2 | How much does each context layer change the answer? | A3, A4, A5 | request with the question only | change in the answer when adding and removing (ablation) the system prompt, examples and documents |
| U01-C3 | Does the model find a planted fact as the context grows and gains distractors? | A5, A6, A7 | deterministic search in Python (100% on literal search, zero cost) | accuracy by position (start/middle/end), by context size and with/without distractors; cost per question |
| U01-C4 | Is a rule given at the start of the conversation still followed 30 turns later? | A4, A6, A7 | rule repeated in the system prompt | rule adherence rate per turn |

**Initial hypotheses (to be revisited before each experiment)**

- **C1:** total input tokens grow quadratically with the number of turns, because each turn resends all the previous ones.
- **C2:** adding irrelevant documents doesn't change the answer to a simple question, but does change it for an ambiguous one.
- **C3:** literal search stays close to 100% at any size; with distractors and with questions that require combining passages, accuracy drops, and more so in the middle of the context.
- **C4:** a rule given only in the first turn is gradually forgotten; repeated in the system prompt, it holds.

**Limitations already known**

- The Lab's corpus is small. Large contexts in C3 will depend on synthetic text, which may be easier or harder than real text.
- The results hold for the model and date tested. Another model may behave differently.

---

## Completion criterion

- All Part A exercises answered in my own words and discussed.
- The four experiments run, each with a document in `docs/experiments/` and aggregated results.
- The understanding check below completed.

## Understanding check

In proportion to the activity ([ADR 0003](../decisions/0003-exercises-and-understanding-checks.md)). Mark "not applicable" with the reason when that is the case.

- **Explain:** without looking at this document, the difference between available and used context, and why the context window doesn't measure real capacity.
- **Predict:** before running C3, predict at which position and at which context size accuracy drops first.
- **Modify:** rewrite the request from exercise 1 in module A8 applying what the experiments showed.
- **Defend:** justify, against the alternative "send everything in the context", the context assembly chosen.

## Terms for the glossary

Added to `docs/GLOSSARY.md` in my own words when the lesson is done: stateless, context window, system context, application context, few-shot, self-attention (intuition), available vs used context, ablation, context pollution, distractor, lost in the middle, context rot, needle in a haystack, multi-hop, context engineering, prompt caching. The term "Token" stops being "(to be expanded)".

## Findings

To be filled in during the lesson.
