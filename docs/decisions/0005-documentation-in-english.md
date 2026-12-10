# 0005. Documentation, file names and code in English

- Status: accepted
- Date: 2026-12-10
- Supersedes: item 11 of [ADR 0001](0001-technology-and-organization.md) (documentation in pt-BR)

## Context

ADR 0001 chose Brazilian Portuguese for the documentation, so that learning would happen in the native language. Since then, the Lab has become one of the main projects in the project owner's public portfolio, at a time when she is looking for work, including at international companies. Recruiters and reviewers outside Brazil can't read the documents, which are exactly what shows the Lab's value: questions, hypotheses, decisions and findings.

The project owner also prefers all her GitHub repositories in English: names, READMEs and files.

## Decision

1. **All documentation is in English**: README, CLAUDE.md, `docs/` (vision, roadmap, architecture, glossary, ADRs, experiments, units and exercises) and the READMEs of each folder.
2. **File names and code are in English too**, including test names and comments. Portuguese file names were renamed (for example, `0001-tecnologia-e-organizacao.md` → `0001-technology-and-organization.md`, `U01-L1-contexto.md` → `U01-L1-context.md`, `test_ambiente.py` → `test_environment.py`).
3. **Conversation can stay in Portuguese.** Explanations in a session, voice or chat, follow the language the project owner uses. Only what is written to the repository is in English.
4. **Status vocabulary:** idea · planned · in progress · done · abandoned.
5. Historical content is translated, not rewritten: decisions keep their original date and meaning.

## Alternatives considered

- **Keep pt-BR:** better for learning in the native language, but hides the portfolio from most of the international market.
- **Bilingual documents (pt-BR and English side by side):** doubles the maintenance, and two versions drift apart over time, especially with two agents editing the repository.
- **English README only, everything else in pt-BR:** the first page reads well, but anyone who clicks further hits Portuguese, and the depth of the work is in the inner documents.

## Consequences

- The project owner reads and writes the Lab's documents in English. Her English is fluent, so the learning cost is low, and technical vocabulary is already in English.
- Every agent that edits the repository (Claude Code and ChatGPT) must write in English. `CLAUDE.md` states this rule.
- Links to renamed files were updated across the documentation. Links from outside the repository to the old names break.
- Revisit if writing in English starts getting in the way of understanding, which is the Lab's main measure of success.
