# E01: Reading street banners with a VLM

- Status: planned
- Path steps: 1 (Fundamentals), 2 (Evaluation) and 3 (Vision)
- Code: `experiments/e01_banner_vlm/` (not created yet)
- Dates: start — · end —

The experiment has two stages, done **one at a time**. E01-B only starts after E01-A is done and understood.

## 1. Problem investigated

When the player enters a street, GTA VI shows a banner with its name near the minimap. GTA VI Companion reads that banner with Apple Vision OCR, but it depends on a fixed screen crop, on waiting for the right interface (minimap visible) and on confirming the reading twice. The question is whether a VLM, which "understands" the whole image, does this in a simpler or more accurate way.

## 2. Question and hypothesis

- **Question:** can a Vision-Language Model identify the name of a street in a GTA VI screenshot?
- **Initial hypothesis:** yes, with accuracy close to OCR, but with much higher latency and cost. The VLM's advantage would be telling the banner apart from other text on screen (for example, pause map labels) without hand-written rules. This hypothesis will be revisited before E01-B.

---

## E01-A: First integration with a VLM

**Goal:** understand how an image reaches a multimodal model and how to interpret the answer.

**Scope:**
- take an image;
- send it to a VLM through the Gemini API, on the free tier (ADR 0004);
- ask a question about the visual content;
- get a structured JSON answer;
- validate that answer;
- show the result in a simple way.

**Out of scope:** evaluation with a dataset, metrics and comparison with OCR.

**Concepts to learn:**
- what a VLM is;
- how multimodal input works;
- how images are sent to models (format, size, tokens);
- how an AI API works (request, response, authentication, errors);
- structured output;
- validating structured answers.

**Decisions to make in the session** (with an explanation first):
- how to send the image (base64 or another format);
- how to get JSON (an instruction in the prompt, tool use or another API mechanism);
- how to validate the JSON (by hand or with a library);
- which model to use for the first call;
- how to test without using up the free tier quota (see DS-03);
- how to respect the requests-per-minute limit.

**Completion criterion:** the script works with a real image, and I can explain each part of it and change the question and the answer format on my own.

---

## E01-B: VLM vs Apple Vision OCR

Starts only after E01-A.

**Initial plan:**
- build a golden set of about 50 hand-labeled images (labels in `datasets/`, images read from `GTA_COMPANION_DATA_DIR`);
- include hard cases: no banner, pause map, active GPS route;
- compare the VLM reading with the Apple Vision baseline;
- measure accuracy, latency and cost. On the free tier the money cost is zero, so measure **tokens per image** and compute what it would cost at the paid rates;
- produce a report with results, limitations and possible improvements.

**To define before running:** how to compare names (exact or normalized), the success criterion and which models to compare.

---

## 3–9. Concepts, methodology, results, limitations, findings, next questions

To be filled in during the experiment (see `TEMPLATE.md`).
