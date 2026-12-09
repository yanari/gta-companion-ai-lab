# Decisões (ADRs)

Um ADR (Architecture Decision Record) registra uma decisão técnica: o contexto, o que foi decidido, as alternativas e as consequências. Serve para lembrar o *porquê* meses depois.

Regras:

- Um arquivo por decisão: `NNNN-titulo-curto.md`, com numeração sequencial.
- Um ADR aceito não é apagado. Se a decisão mudar, cria-se um novo ADR que substitui o antigo, e o antigo passa a ter o status "substituído por NNNN".

| # | Decisão | Status |
|---|---|---|
| [0001](0001-tecnologia-e-organizacao.md) | Tecnologia e organização inicial | aceito (item 4 substituído por 0004) |
| [0002](0002-unidades-de-aprendizado.md) | Unidades de aprendizado (`docs/units/`) e U01 no roadmap | aceito |
| [0003](0003-exercicios-e-verificacao-de-compreensao.md) | Exercícios (`docs/exercises/`, `exercises/`), verificação de compreensão e U02 no roadmap | aceito |
| [0004](0004-gemini-free-tier-como-primeiro-provedor.md) | Gemini API (free tier) como primeiro provedor, no lugar da Anthropic | aceito |

## Modelo

```markdown
# NNNN. Título

- Status: proposto | aceito | substituído por NNNN
- Data: AAAA-MM-DD

## Contexto
Qual problema ou situação exige uma decisão.

## Decisão
O que foi decidido.

## Alternativas consideradas
Opções e por que não foram escolhidas.

## Consequências
O que fica mais fácil, o que fica mais difícil, quando rever.
```
