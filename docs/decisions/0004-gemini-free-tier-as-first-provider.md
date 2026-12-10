# 0004. Gemini API (free tier) as the first provider

- Status: accepted
- Date: 2026-12-08
- Supersedes: item 4 of [ADR 0001](0001-technology-and-organization.md) (Anthropic API as the first provider)

## Context

ADR 0001 chose the Anthropic API as the first provider. During setup, logging in through the `ant` CLI worked, but the first real call came back with `400 invalid_request_error`: "Your credit balance is too low". The Console organization has no credits, and using Anthropic would require buying them.

The Lab is being built with no income at the moment, so **cost is a real constraint**, not a preference. At the same time, the project owner subscribes to Google AI Pro.

Cost options gathered on 2026-12-08:

| Option | Cost to start |
|---|---|
| Anthropic API | buying credits (a few dollars) |
| Gemini API, Google AI Pro monthly credits | a minimum $5 prepayment in Google Cloud billing to be able to use the credits |
| **Gemini API, free tier** | **$0**: no card and no billing, with usage limits |

## Decision

1. **The Gemini API, on the free tier, is the Lab's first provider**, starting with E01-A.
2. Use **Google's official SDK** (`google-genai`), with no abstraction frameworks. Item 5 of ADR 0001 still applies.
3. Authentication with a **Google AI Studio key** in `GEMINI_API_KEY`, in `.env`.
4. Start with the **Flash / Flash-Lite** models, which are on the free tier and accept images. The exact model is chosen in the E01-A session, after checking the limits in AI Studio.
5. The model call stays isolated in one small function per experiment. That keeps the door open for comparing providers.
6. **No charges without an explicit decision.** Google Cloud billing (and with it the AI Pro credits) is only enabled if the free tier isn't enough for an experiment, and that will be recorded in an ADR.
7. **Only send the free tier data that Google may see.** On the free tier, Google may use the content sent to improve its products. Game screenshots may go; personal data, credentials or private files may not.

## Alternatives considered

- **Buy Anthropic credits:** keeps the original plan and documentation, but costs money from day one.
- **Use the Google AI Pro monthly credits:** requires the $5 prepayment. Kept in reserve, in case the free tier limits turn out too small.
- **A small local model (through MLX):** zero cost and no request limit, but requires learning local inference before the first API call. That goes against the path's order: local inference is an E02 topic.

## Consequences

- **The learning doesn't change.** VLMs, multimodal input, structured output and validation exist in both providers. The API names change: in Gemini, the history goes in `contents`, the roles are `user` and `model` and general instructions go in `system_instruction`. In Anthropic, the equivalents are `messages`, `user`/`assistant` and `system`.
- **Usage limits:** 2026 reports mention about 5 requests per minute on the free tier, and Google no longer publishes the table; the real value shows in AI Studio. Scripts have to respect that limit, for example by waiting between calls. E01-B (~50 images) fits within it.
- **Changing limits:** free tier models and limits change often. Documented results must record the model and the date.
- **Anthropic is left for later:** the `ant` CLI login stays configured. A future experiment may compare providers, then with credits bought on purpose.
- **Revisit when:** the free tier isn't enough for an experiment, or there is budget to compare providers.
