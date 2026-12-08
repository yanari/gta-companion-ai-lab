# 0002. Unidades de aprendizado

- Status: aceito
- Data: 2026-12-08

## Contexto

Até aqui o Lab tinha um só tipo de documento de trabalho: o experimento (`docs/experiments/`), que parte de uma pergunta e compara IA com um método tradicional.

A unidade **Contexto e Memória em Sistemas de IA** pede outra coisa: uma base conceitual (como o contexto funciona, por que memória existe, quando RAG faz sentido) **antes** dos experimentos. O template de experimento foi feito para responder a uma pergunta só e não tem lugar para explicações, exemplos e exercícios de compreensão.

A unidade também antecipa temas que o roadmap deixava para depois: RAG (etapa 5) e Memory (etapa 7, "só se necessário").

## Decisão

1. **Novo tipo de documento: unidade de aprendizado**, em `docs/units/`. Cada unidade tem um ID (`U01`, `U02`…) e é dividida em lições. Cada lição tem um documento próprio: `docs/units/UXX-LY-<tema>.md`.
2. **Cada lição tem duas partes, nesta ordem:**
   - **Parte conceitual independente:** explicações, exemplos e exercícios de compreensão, sem código. Ela precisa fazer sentido mesmo se nenhum experimento for rodado.
   - **Experimentos planejados:** hipóteses que a parte conceitual levanta, cada uma com baseline e métrica.
3. **Experimentos de uma unidade seguem as regras de qualquer experimento:**
   - ID ligado à lição, por exemplo `U01-C3`;
   - documento próprio em `docs/experiments/`, seguindo `TEMPLATE.md`, criado só quando o experimento for começar;
   - código em `experiments/<id>_<nome>/`, por exemplo `experiments/u01_c3_needle/`.
4. **A unidade U01 é intercalada no roadmap:** E01-A → U01-L1 → E01-B → U01-L2 → E02/E03.
5. **Corpus da U01:** a documentação do próprio Lab, mais textos sintéticos escritos para o experimento quando for preciso. A U01 não depende dos dados do GTA VI Companion nem de outros projetos.
6. **Abordagem investigativa na Lição 2:** embeddings, RAG e memória persistente são estudados como respostas possíveis a problemas específicos. Implementar qualquer um deles não é um objetivo em si. O resultado "não precisamos disso aqui" é válido.

## Alternativas consideradas

- **Tratar tudo como experimentos (E04, E05…) no `TEMPLATE.md` atual:** não cria um tipo novo de documento, mas mistura teoria com resultados e deixa a parte conceitual dependente do código.
- **Um documento único por unidade:** mais simples, mas um documento com as duas lições ficaria longo demais para revisar e para marcar o status de cada lição.
- **Fazer a unidade depois do E03:** os embeddings já estariam aprendidos, mas contexto é a base de qualquer prompt, inclusive do E01-B, e chegaria tarde demais.
- **Fazer a unidade antes do E01-A:** os experimentos precisam de uma chamada à API, que é justamente o que o E01-A ensina.
- **Usar as observações do GTA VI Companion como corpus:** dariam volume para contextos longos, mas criariam dependência de outro projeto numa unidade que é sobre conceitos gerais.

## Consequências

- O roadmap ganha duas etapas novas, e o E01-B passa a vir depois da Lição 1. O escopo dos experimentos existentes não muda.
- A documentação do Lab tem cerca de 4.300 palavras (estimativa: ~6 mil tokens). Experimentos que precisem de contextos maiores vão completar o corpus com texto sintético, e essa limitação fica registrada em cada um.
- Embeddings vão exigir uma dependência nova (API de terceiros ou modelo local). A escolha fica para a Lição 2, com um ADR próprio, e só se um experimento mostrar que é necessária.
- `README.md`, `docs/ARCHITECTURE.md` e `CLAUDE.md` passam a citar `docs/units/` e as regras deste ADR.
- Rever esta decisão se uma segunda unidade não couber no formato "parte conceitual + experimentos".
