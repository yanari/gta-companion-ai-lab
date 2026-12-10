# Exercícios

Aprendizados menores que nascem de dificuldades reais do desenvolvimento do Lab ou de necessidades dos experimentos. Regras e formato no [ADR 0003](../decisions/0003-exercicios-e-verificacao-de-compreensao.md).

- **Micro-exercício (`MX`)**: 10–30 min, "eu entendo isto?".
- **Desafio prático (`DS`)**: 30–90 min, resultado verificável. Código em `exercises/<id>_<nome>/`.

O documento completo de cada exercício é criado a partir do [TEMPLATE.md](TEMPLATE.md) **só quando o exercício começa**. Até lá, vale a ficha resumida abaixo.

**Origem:** **experiência** = dificuldade vivida no Lab · **lacuna** = conhecimento que um experimento vai exigir · **sugestão** = ideia pedagógica nova.

## Índice

| ID | Título | Dif. · tempo | Quando | Origem | Status |
|---|---|---|---|---|---|
| [MX-01](MX-01-pyproject-uvlock-venv.md) | `pyproject.toml`, `uv.lock` e `.venv`: quem é quem | fácil · 20 min | **pré-requisito do E01-A** | experiência | em andamento |
| MX-02 | Onde vive cada mudança: working tree, commit, push e permissões | fácil · 20 min | trilha independente | experiência | planejado |
| MX-03 | Revisar um diff real antes de aprovar | médio · 25 min | trilha independente | experiência | planejado |
| MX-04 | Anatomia de uma requisição autenticada | médio · 25 min | **pré-requisito do E01-A** | lacuna | planejado |
| MX-05 | Ler o próprio código e os próprios erros | médio · 30 min | depois do E01-A | lacuna | planejado |
| MX-06 | Mesma pergunta, cinco respostas: reprodutibilidade | fácil · 20 min | antes do E01-B | sugestão | planejado |
| MX-07 | De pergunta vaga a hipótese testável | médio · 30 min | depois da U01-L2, antes do E02 | experiência | planejado |
| DS-01 | A mesma chamada via `curl` e via SDK | médio · 45 min | durante o E01-A | lacuna | planejado |
| DS-02 | Validador de resposta estruturada, com testes | médio · 60–90 min | durante o E01-A | lacuna | planejado |
| DS-03 | Testar sem gastar créditos | difícil · 60 min | durante o E01-A | lacuna | planejado |
| DS-04 | Normalizar nomes de rua | médio · 45–60 min | antes do E01-B | lacuna | planejado |
| DS-05 | Métricas a partir de resultados fictícios | médio · 60 min | antes do E01-B | lacuna | planejado |
| DS-06 | Quando a IA interpreta errado? Ambiguidade e grounding espacial | médio · 60–90 min | depois da U01-L1 | experiência | planejado |

Só **MX-01** e **MX-04** (~45 min) precisam vir antes do E01-A. Os outros não bloqueiam experimentos.

## Fichas resumidas

### MX-01: `pyproject.toml`, `uv.lock` e `.venv`: quem é quem

- **Motivação:** o projeto não rodava porque o `uv` não estava instalado, e foi preciso entender instalação, sincronização de dependências e execução de testes.
- **Objetivo:** explicar o papel de cada arquivo, comparando com `package.json`, `package-lock.json` e `node_modules`.
- **Pergunta antes:** "Se o `uv.lock` não existisse, o que poderia dar diferente na máquina de outra pessoa?"
- **Tarefa:** prever o que acontece ao apagar `.venv/` e rodar `uv sync`, depois conferir. Explicar com suas palavras as alternativas do ADR 0001 (`pip`, `venv`, Poetry).
- **Concluído quando:** a previsão foi registrada antes do teste e a diferença entre declarar e travar uma dependência está explicada.

### MX-02: Onde vive cada mudança

- **Motivação:** dúvidas sobre a relação entre ambiente local e repositório remoto, e sobre como o Claude Code interage com o repositório e com as permissões do GitHub.
- **Objetivo:** desenhar o caminho de uma alteração: working tree → staging → commit local → push → GitHub. Marcar em que ponto age cada regra de autorização do `CLAUDE.md`.
- **Pergunta antes:** "O Claude Code fez um commit. Alguém no GitHub já consegue ver essa mudança?"
- **Tarefa:** acompanhar um commit real do Lab entre o commit e o push, com `git status -sb`. Investigar uma hipótese do histórico: o commit `7e0e03f` tem um nome de autor diferente dos outros. Por que dois commits do mesmo projeto podem ter autores diferentes?
- **Concluído quando:** o diagrama mostra os quatro estados e as regras de autorização, e a hipótese foi confirmada ou descartada.

### MX-03: Revisar um diff real antes de aprovar

- **Motivação:** foi preciso revisar alterações antes de aprovar mudanças.
- **Objetivo:** ler um `git diff` e avaliar o impacto e o risco de cada mudança.
- **Pergunta antes:** "Que perguntas você faz a um diff antes de aprovar?"
- **Tarefa:** ler `git show d5ff226 -- CLAUDE.md`. Que comportamento futuro do Claude Code essa linha muda? Que risco ela traz? Montar sua lista de perguntas de revisão.
- **Concluído quando:** existe uma lista de perguntas de revisão sua, aplicada a esse diff.

### MX-04: Anatomia de uma requisição autenticada

- **Motivação:** o E01-A faz a primeira chamada a uma API de IA, e HTTP, autenticação e erros ainda não foram estudados.
- **Objetivo:** reconhecer método, URL, headers, body, status e corpo de erro numa chamada à Gemini API (`generateContent`).
- **Pergunta antes:** "Qual é a diferença entre um erro 401 e um 429, e qual deles adianta tentar de novo?" Conferir os códigos na documentação oficial.
- **Tarefa:** analisar uma requisição e uma resposta escritas em papel e achar o erro plantado. Explicar por que a API key fica no `.env`, por que o `.env` está no `.gitignore` e o que fazer se uma chave vazar.
- **Concluído quando:** o erro plantado foi encontrado e a explicação sobre a chave está escrita.

### MX-05: Ler o próprio código e os próprios erros

- **Motivação:** a transição de TypeScript para Python e a necessidade de depurar sozinha.
- **Objetivo:** ler código Python e tracebacks com segurança.
- **Pergunta antes:** "Qual é o equivalente Python de `undefined`, de `try/catch` e de um objeto literal?"
- **Tarefa:** explicar o script do E01-A linha a linha. Quebrar o script de propósito (chave inválida, campo faltando) e ler o traceback de baixo para cima.
- **Concluído quando:** cada erro provocado foi previsto antes de rodar e explicado depois.

### MX-06: Mesma pergunta, cinco respostas

- **Motivação:** nenhum documento do Lab trata de não-determinismo, e isso afeta toda comparação entre prompts e modelos.
- **Objetivo:** entender por que a mesma chamada pode dar respostas diferentes e o que registrar para um resultado ser reproduzível.
- **Pergunta antes:** "Se a resposta muda a cada chamada, como comparar dois prompts de forma justa?"
- **Tarefa:** enviar o mesmo prompt 5 vezes, comparar as respostas e montar uma lista do que precisa ser registrado (modelo, data, parâmetros, prompt).
- **Concluído quando:** a lista de registro está pronta e foi aplicada ao documento do E01-B.

### MX-07: De pergunta vaga a hipótese testável

- **Motivação:** dificuldade em definir problema, hipótese, métrica e escopo de um experimento.
- **Objetivo:** transformar uma pergunta vaga num experimento que pode dar errado.
- **Pergunta antes:** "Que resultado provaria que sua hipótese está errada?"
- **Tarefa:** reescrever "o VLM é bom em mapas?" no formato do `docs/experiments/TEMPLATE.md`, usando o E02 como material.
- **Concluído quando:** as seções 1, 2 e 4 do E02 têm uma proposta sua, com critério de sucesso definido antes de rodar.

### DS-01: A mesma chamada via `curl` e via SDK

- **Motivação:** entender o que acontece por baixo de um SDK e comparar uma chamada HTTP direta com o uso do SDK.
- **Objetivo:** saber o que o SDK faz por você (autenticação, serialização, retries, tipos, erros).
- **Pergunta antes:** "O que você espera que o SDK faça que o `curl` não faz?"
- **Tarefa:** fazer a mesma chamada de texto com `curl` (sem dependência nova) e com o SDK do E01-A.
- **Concluído quando:** a tabela "o que o SDK esconde" está preenchida e comparada com a sua previsão.

### DS-02: Validador de resposta estruturada, com testes

- **Motivação:** decisão em aberto no E01-A: "como validar o JSON (validação manual ou com uma biblioteca)".
- **Objetivo:** validar dados vindos de fora do programa e tratar erros de forma explícita.
- **Pergunta antes:** "Que formas erradas a resposta do modelo pode ter, mesmo quando você pede JSON?"
- **Tarefa:** escrever uma função pura que valida o dict devolvido pelo modelo e testes para casos malformados. Decidir entre validação manual e uma biblioteca (dependência nova só com aprovação) e escrever o ADR dessa decisão.
- **Concluído quando:** os testes passam e o ADR foi escrito por você.

### DS-03: Testar sem gastar créditos

- **Motivação:** decisão em aberto no E01-A e no `ARCHITECTURE.md`: como testar sem chamar a API real.
- **Objetivo:** isolar dependências externas para testar a lógica de forma rápida, gratuita e repetível.
- **Pergunta antes:** "Que parte do E01-A depende da API, e que parte é lógica sua que dá para testar sozinha?"
- **Tarefa:** isolar a chamada ao modelo numa função, criar um *fake* (versão que devolve respostas fixas) para os testes e marcar à parte os testes que chamam a API real.
- **Concluído quando:** `uv run pytest` roda sem rede e sem chave, e os testes reais rodam só quando pedidos.

### DS-04: Normalizar nomes de rua

- **Motivação:** decisão em aberto no E01-B: "como comparar nomes (exato ou normalizado)".
- **Objetivo:** definir e testar regras de comparação de texto, sabendo o que cada regra aceita e o que ela esconde.
- **Pergunta antes:** "Que diferenças entre dois nomes você considera erro, e quais considera equivalência?"
- **Tarefa:** escrever `normalize(nome) -> str` cobrindo acentos, caixa, espaços e abreviações ("St." vs "Street"), com testes de casos-limite.
- **Concluído quando:** cada regra tem um teste e uma justificativa.

### DS-05: Métricas a partir de resultados fictícios

- **Motivação:** o E01-B exige definir métricas antes de rodar, e ler JSONL e calcular métricas ainda não foram praticados.
- **Objetivo:** calcular acurácia, taxa de abstenção, latência (p50 e p95) e custo a partir de um arquivo de resultados.
- **Pergunta antes:** "Se o modelo responde 'sem banner' quando não tem certeza, isso conta como acerto, erro ou outra coisa?"
- **Tarefa:** ler um JSONL de resultados inventados e calcular as métricas.
- **Concluído quando:** um caso calculado à mão bate com o resultado do código.
- **Observação:** pode ser absorvido pelo E01-B se a execução mostrar que os dois se repetem. A decisão é tomada no começo do E01-B.


### DS-06: Quando a IA interpreta errado? Ambiguidade e grounding espacial

- **Motivação:** uma instrução de localização no jogo mencionava a placa de identificação de Belleville. A expressão foi interpretada como se pudesse indicar uma placa direcional, alterando a leitura do trajeto. O episódio levanta a hipótese de que uma interpretação inicial equivocada de um objeto ou termo pode contaminar o raciocínio espacial posterior.
- **Objetivo:** investigar como diferentes LLMs interpretam instruções com ambiguidade linguística e referências visuais, se distinguem evidência de suposição e se reconhecem quando precisam pedir esclarecimentos.
- **Pergunta antes:** "O modelo está identificando o que a fonte realmente mostra e diz, ou está completando as lacunas com uma narrativa plausível?"
- **Tarefa:** apresentar as mesmas imagens e instruções, sem revelar a interpretação da usuária, a Gemini, GPT e Claude em conversas separadas. Pedir que cada modelo explique o trajeto, identifique possíveis ambiguidades e diferencie observações de inferências. Comparar as respostas e, quando possível, verificar a referência espacial no jogo.
- **Critérios de avaliação:** identificação da placa como sinal de identificação de Belleville (e não assumir que é direcional); reconhecimento de ambiguidades; suposições não sustentadas; pedido de esclarecimento; consistência entre evidências e conclusão. Separar o que é sustentado pelo texto, pelas imagens e pelo ambiente do jogo.
- **Conceitos:** ambiguity resolution, premature disambiguation, ambiguity collapse, visual grounding, spatial reasoning e uncertainty calibration.
- **Concluído quando:** existe uma comparação reproduzível dos três modelos, com prompts e condições registrados, evidências separadas de inferências e análise dos erros e incertezas. Nenhum modelo é tratado automaticamente como ground truth.
