# 0003. Exercícios e verificação de compreensão

- Status: aceito
- Data: 2026-12-08

## Contexto

Até aqui o Lab tinha dois tipos de trabalho: **experimentos** (uma pergunta, uma hipótese, um baseline, métricas) e **unidades** (parte conceitual antes de experimentos, ADR 0002).

Faltava um lugar para aprendizados menores, que nascem de dificuldades reais do desenvolvimento: instalar e entender o `uv`, revisar um diff antes de aprovar, distinguir commit de push, entender uma requisição HTTP autenticada, testar código que chama uma API paga sem gastar créditos. Transformar cada um desses temas num experimento seria artificial, e deixá-los sem registro faz o aprendizado se perder.

Também faltava um critério comum para dizer quando algo foi **entendido**, e não só feito.

## Decisão

### 1. Exercícios como terceiro tipo de trabalho

| Tipo | Tamanho | Pergunta que responde | Onde fica |
|---|---|---|---|
| **Micro-exercício** (`MX-NN`) | 10–30 min | "eu entendo isto?" | `docs/exercises/` |
| **Desafio prático** (`DS-NN`) | 30–90 min | "eu consigo fazer isto, com resultado verificável?" | `docs/exercises/` + código em `exercises/` |
| **Experimento** (`ENN`, `UXX-CN`) | várias sessões | "o que os dados mostram?" | `docs/experiments/` + `experiments/` |
| **Unidade** (`UXX-LY`) | várias sessões | "como este tema funciona?" | `docs/units/` |

- O índice dos exercícios fica em `docs/exercises/README.md`, com uma ficha resumida de cada um.
- O documento completo de cada exercício (`docs/exercises/<ID>-<nome>.md`, a partir de `docs/exercises/TEMPLATE.md`) é criado **só quando o exercício começa**.
- O código dos desafios fica em `exercises/<id>_<nome>/`, por exemplo `exercises/ds02_validador/`, com os testes ao lado. Exercícios não importam código de experimentos, e experimentos não importam código de exercícios.
- Um exercício nunca vira experimento por conveniência. Se um exercício revelar uma pergunta que precisa de dados, ela vira um experimento novo, com documento próprio.

### 2. Regras pedagógicas dos exercícios

- Cada exercício nasce de uma necessidade identificada e registra a origem: **experiência** (dificuldade vivida), **lacuna** (conhecimento que um experimento vai exigir) ou **sugestão** (ideia pedagógica nova).
- Cada um tem uma **pergunta para responder antes de começar** e um campo **"Minha resposta"**, preenchido antes de qualquer solução ser mostrada.
- A solução não é entregue antes da tentativa.
- O documento é **autocontido**: dá para usá-lo com outra ferramenta (por exemplo, o ChatGPT como tutora) sem depender do `CLAUDE.md`.
- O exercício deve ensinar algo reaproveitável fora do Lab.
- Exercícios não atrasam experimentos: só os marcados como **pré-requisito** precisam vir antes.

### 3. Verificação de compreensão

Todo exercício, lição e experimento termina com quatro testes:

1. **Explicar:** explicar o resultado sem consultar o material.
2. **Prever:** dizer o que acontece se algo mudar, antes de testar.
3. **Modificar:** alterar sozinha uma parte (código, prompt, métrica ou argumento).
4. **Defender:** justificar a escolha feita contra a principal alternativa.

A aplicação é **proporcional à atividade**. Um micro-exercício conceitual pode cobrir "modificar" reescrevendo um argumento ou um diagrama, sem código. Um teste que não se aplica é marcado "não se aplica", com o motivo.

### 4. U02 no roadmap

As etapas 7 e 8 do roadmap viram a unidade **U02: Integrações, ferramentas e agentes**:

- **U02-L1:** Integrações e ferramentas (tools, conectores, plugins; exercício U02-C1 com o conector do GitHub). Incluída ao juntar com o commit 4cc49b7.
- **U02-L2:** Tool Calling e Single Agent.
- **U02-L3:** Multi-Agent Systems.

A parte conceitual de Multi-Agent é **garantida** na trilha. A implementação é **condicional**: só acontece se um experimento comparativo (single-agent vs multi-agent no mesmo problema) justificar.

O fluxo ChatGPT + Claude Code entra como **estudo de caso**, não como exemplo pronto de arquitetura multi-agent. A pergunta é justamente onde ele se encaixa entre três coisas diferentes:

- colaboração entre ferramentas;
- agentes individuais;
- um sistema multi-agent formal.

## Alternativas consideradas

- **Transformar os temas em experimentos:** dá peso demais a assuntos pequenos e polui o roadmap de experimentos.
- **Exercícios dentro das unidades:** misturaria temas transversais (git, ambiente, HTTP) com o tema da unidade.
- **Exercícios dentro das pastas dos experimentos:** prenderia aprendizados reaproveitáveis a um experimento específico.
- **Criar já os documentos dos 12 exercícios:** documentos escritos cedo demais desatualizam antes de serem usados. O índice com fichas resumidas preserva a proposta sem esse custo.
- **Verificação de compreensão igual para tudo:** exigir código em exercícios conceituais seria artificial. Daí a regra de proporcionalidade.

## Consequências

- O pytest passa a procurar testes também em `exercises/` (`testpaths` no `pyproject.toml`).
- O `TEMPLATE.md` de experimentos ganha a seção de verificação de compreensão. A Lição 1 da U01 também.
- O índice de exercícios precisa ser mantido junto com o roadmap.
- O DS-05 (métricas com dados fictícios) pode ser absorvido pelo E01-B se a execução mostrar que os dois se repetem. Essa decisão é tomada no começo do E01-B.
- Rever esta decisão se os exercícios começarem a crescer até o tamanho de experimentos, ou se ninguém consultar o índice.
