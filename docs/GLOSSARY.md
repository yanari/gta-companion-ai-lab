# Glossary

Technical concepts of the lab, explained in plain words.

Items marked **(to be expanded)** are first definitions. They will be rewritten in my own words after the experiment that uses them.

## Fundamentals

**API (Application Programming Interface)**: a way for one program to talk to another. Here, we send an HTTP request to the Gemini API (Google) with text and an image and get the model's answer back.

**SDK (Software Development Kit)**: an official library that makes an API easier to use. It handles authentication, request format and errors.

**Free tier**: the free usage band of an API, with limits (for example, requests per minute and per day). Going over the limit returns a `429` error, not a charge.

**Rate limit**: how many requests an API accepts in a given time window.

**Token**: a piece of text (or of an image) that the model processes. The cost and the size limit of calls are measured in tokens. **(to be expanded in E01-A)**

**Structured output**: asking the model for an answer in a defined format, such as JSON with fixed fields, instead of free text. It makes the answer easier to use in code and to validate. **(to be expanded in E01-A)**

## Vision

**Classical Computer Vision (CV)**: vision techniques that don't learn from data, such as detecting circles, contours and colors with rules. Example: the GTA VI Companion minimap detector, built with OpenCV.

**OCR (Optical Character Recognition)**: extracting text from an image. The Lab's baseline is Apple Vision, an OCR that runs locally on macOS.

**VLM (Vision-Language Model)**: a model that takes an image and text and answers in text. You can ask "which street appears on this screen?". **(to be expanded in E01-A)**

**Multimodal**: a model or input that mixes data types, such as text and image together.

## Evaluation

**Baseline**: a reference method for comparing a new result. Without a baseline, "80% accuracy" doesn't tell you whether that is good or bad.

**Golden set**: a small set of examples whose correct answers were checked by hand. It is the ruler for measuring any method. **(to be expanded in E01-B)**

**Ground truth**: the correct answer for an example, used to measure accuracy.

**Accuracy**: the share of correct answers over the total.

**Latency**: the time between sending the question and receiving the answer.

## Embeddings (E03)

**Embedding**: a list of numbers (a vector) that represents the meaning of a text or image. Similar things end up with close vectors. **(to be expanded in E03)**

**Cosine similarity**: how much two vectors point in the same direction. It ranges from -1 to 1; the closer to 1, the more similar.

**Nearest neighbor**: given a new example, find the most similar known example and use its label.

**Data leakage**: when information from the test data "leaks" into the training or reference data, inflating the result. Example: evaluating with a frame that is almost identical to one already in the reference set.
