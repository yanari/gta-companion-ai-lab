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

As preferências de interação da dona do projeto ficam na configuração global do Claude Code (`~/.claude/CLAUDE.md`, fora deste repositório). Este arquivo só complementa essa configuração.

Outros agentes, ferramentas ou máquinas não carregam o arquivo global. Para eles, o essencial é:

- Conversa (voz ou chat) serve para explicar conceitos e discutir ideias, alternativas e decisões.
- Prompts, comandos, código, configurações e documentação vão sempre por escrito, completos e prontos para copiar, com o objetivo explicado antes.
- Compreensão vale mais que velocidade.
- Commits, pushes e alterações no GitHub só com autorização prévia.
- **Sincronizar antes de editar.** Mais de um agente altera este repositório: o Claude Code, localmente, e o ChatGPT, direto no GitHub pelo conector. Quem trabalha localmente roda `git fetch` e, se `origin/main` estiver à frente, `git pull` antes de editar qualquer arquivo. Quem commita direto no GitHub parte da versão mais recente de `main`. Se um push for recusado, mostre o commit remoto antes de juntar; conflitos de conteúdo são resolvidos pela dona do projeto, não por escolha automática de um lado.

Neste laboratório, o "Processo de trabalho" acima é mais rígido que a regra global: conceito novo sempre passa pelos seis passos antes de virar código.

## Regras do repositório

- **Nunca modificar** o projeto GTA VI Companion. Ele é só leitura.
- **Nunca commitar** imagens do jogo, datasets proprietários, credenciais ou material com direitos autorais. O repositório é público.
- Dados de gameplay são lidos pelo caminho em `GTA_COMPANION_DATA_DIR` (ver `.env.example`). Não copiar imagens.
- Resultados commitados são agregados (métricas, tabelas). Rótulos em texto (JSONL/CSV) podem ser commitados.
- Python 3.12, uv, pytest. SDKs oficiais, sem LangChain ou frameworks parecidos.
- **Nova dependência só com justificativa e aprovação.** Adicione com `uv add`, explicando por que é necessária.
- Não criar infraestrutura para problemas que ainda não existem. `lab/` (código compartilhado) só nasce quando um código se repetir em pelo menos 3 experimentos.
- Provedor atual: **Gemini API no free tier**, com o SDK `google-genai` (ADR 0004). A chamada ao modelo fica isolada num ponto do código de cada experimento, para facilitar comparações futuras. Não implementar multi-provedor.
- **Custo zero por padrão.** Nunca ativar faturamento, usar modelo pago ou gastar créditos sem decisão explícita dela (registrada em ADR). Respeitar os limites do free tier (pedidos por minuto).
- Só enviar ao free tier conteúdo que pode ser visto pelo Google (screenshots do jogo, sim; dados pessoais ou credenciais, nunca).

## Documentação

- Em português brasileiro. Termos técnicos ficam em inglês, com explicação em português.
- Cada experimento tem um documento em `docs/experiments/` seguindo `TEMPLATE.md`.
- Unidades de aprendizado ficam em `docs/units/`, um documento por lição (`UXX-LY-<tema>.md`): parte conceitual (explicações, exemplos e exercícios, sem código) antes dos experimentos. Experimentos de unidade usam IDs como `U01-C3` e seguem as regras de qualquer experimento. Ver ADR 0002.
- Exercícios (micro-exercícios `MX-NN` e desafios `DS-NN`) têm índice em `docs/exercises/README.md`. O documento completo, a partir de `docs/exercises/TEMPLATE.md`, só é criado quando o exercício começa, e o código dos desafios fica em `exercises/<id>_<nome>/`. Não entregar a solução antes da tentativa dela: primeiro a pergunta, depois "Minha resposta", depois a discussão. Ver ADR 0003.
- Exercícios, lições e experimentos terminam com a verificação de compreensão (explicar, prever, modificar, defender), aplicada de forma proporcional à atividade.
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
