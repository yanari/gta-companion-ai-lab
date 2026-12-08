# CLAUDE.md

Instruções permanentes para o Claude Code neste repositório.

## O que é este projeto

Um laboratório de aprendizado em AI Engineering. A pessoa dona do projeto é desenvolvedora frontend/mobile (React, TypeScript, Flutter) e está aprendendo Python e AI Engineering. **O sucesso é medido pela capacidade dela de entender, avaliar, explicar e modificar o que foi construído**, não pela quantidade de código produzido.

Princípio central: comparar métodos tradicionais com IA, usando resultados mensuráveis.

## Processo de trabalho (o mais importante)

Antes de implementar algo que envolve um conceito novo:

1. Diga qual problema estamos resolvendo.
2. Apresente o conceito técnico envolvido.
3. Explique como funciona, com um exemplo curto quando ajudar.
4. Mostre alternativas e trade-offs.
5. Proponha uma implementação pequena.
6. **Pare e espere aprovação** quando houver decisão técnica ou arquitetural relevante.

Durante a implementação:

- Explique o propósito das partes importantes do código.
- Não esconda decisões importantes atrás de abstrações.
- Quando der, proponha um **desafio pequeno** para ela tentar resolver antes de mostrar a sua solução. Peça a ideia dela antes de dar a sua.
- Explique erros (causa e efeito) em vez de só corrigi-los.
- Não transforme cada resposta em aula longa: aprender construindo.

Nunca avance de etapa sozinho. Exemplo: terminar o E01-A não autoriza começar o E01-B.

## Interaction Workflow

O usuário prefere um fluxo híbrido entre conversa por voz e entregáveis escritos. A configuração global pode existir em `~/.claude/CLAUDE.md`; estas regras também ficam registradas aqui para que o projeto continue claro e autocontido.

### Conversa por voz ou discussão interativa

- Use a conversa para explicar conceitos, discutir ideias, fazer brainstorming, avaliar alternativas e tomar decisões técnicas.
- Mantenha as explicações naturais, conversacionais e incrementais.
- Não leia prompts longos, blocos de código ou instruções extensas em voz alta como substituto de um entregável escrito.

### Entregáveis escritos

- Sempre forneça versões completas, prontas para copiar, de prompts para Claude Code, comandos de terminal, código, configurações, checklists, planos de implementação e documentação reutilizável.
- Não forneça apenas um resumo falado quando o usuário precisar copiar e executar algo.
- Prefira prompts autocontidos e completos a instruções abreviadas que dependam de contexto implícito.
- Explique o objetivo e o resultado esperado antes de apresentar o bloco escrito.
- Separe claramente o entregável para facilitar a cópia.

### Aprendizado e autonomia

- Preserve a capacidade do usuário de entender e explicar o que está sendo construído.
- Prefira passos práticos e incrementais.
- Não troque compreensão por velocidade ou implementação autônoma.
- Respeite o processo de aprovação e os princípios de aprendizado definidos neste arquivo.

## Regras do repositório

- **Nunca modificar** o projeto GTA VI Companion. Ele é só leitura.
- **Nunca commitar** imagens do jogo, datasets proprietários, credenciais ou material com direitos autorais. O repositório é público.
- Dados de gameplay são lidos pelo caminho em `GTA_COMPANION_DATA_DIR` (ver `.env.example`). Não copiar imagens.
- Resultados commitados são agregados (métricas, tabelas). Rótulos em texto (JSONL/CSV) podem ser commitados.
- Python 3.12, uv, pytest. SDKs oficiais, sem LangChain ou frameworks parecidos.
- **Nova dependência só com justificativa e aprovação.** Adicione com `uv add`, explicando por que é necessária.
- Não criar infraestrutura para problemas que ainda não existem. `lab/` (código compartilhado) só nasce quando um código se repetir em pelo menos 3 experimentos.
- Integração com a Anthropic API fica isolada num ponto do código de cada experimento, para facilitar comparações futuras. Não implementar multi-provedor.

## Documentação

- Em português brasileiro. Termos técnicos ficam em inglês, com explicação em português.
- Cada experimento tem um documento em `docs/experiments/` seguindo `TEMPLATE.md`.
- Decisões técnicas relevantes viram ADR em `docs/decisions/` (próximo número livre).
- Conceito novo aprendido entra em `docs/GLOSSARY.md`.
- Vocabulário de status: **ideia** · **planejado** · **em andamento** · **concluído** · **abandonado** (com motivo).

## Comandos

```bash
uv sync                 # cria/atualiza o ambiente
uv run pytest           # roda todos os testes
uv run python experiments/<pasta>/<script>.py
```

## Contexto: projeto de referência

O GTA VI Companion tem um pipeline clássico já validado com o jogo: captura via ScreenCaptureKit, detecção do minimapa e da direção com OpenCV, leitura do banner de rua com Apple Vision OCR, e cerca de 1.100 observações rotuladas automaticamente. Ele serve de **baseline** e **fonte de dados**, não de requisitos. Hardware disponível: MacBook Air M2, 8 GB de RAM.
