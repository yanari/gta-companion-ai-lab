# U01-L1: Context Engineering, como o contexto funciona

- Unidade: U01, Contexto e Memória em Sistemas de IA
- Status: planejado
- Pré-requisito: E01-A concluído (saber fazer uma chamada à Gemini API)
- Estimativa: parte conceitual em 2 sessões de ~1h30; experimentos em 2 a 3 sessões
- Datas: início — · fim —
- Formato: [ADR 0002](../decisions/0002-unidades-de-aprendizado.md)

## Como usar este documento

A **Parte A** é conceitual e não tem código. Cada módulo traz uma explicação, um exemplo e exercícios de compreensão. Responda aos exercícios por escrito, com suas palavras, **antes** de olhar qualquer resposta. Eles são discutidos na sessão, sem gabarito aqui.

A **Parte B** lista experimentos que testam as hipóteses levantadas na Parte A. Eles só começam depois que a Parte A estiver entendida. Cada um ganha um documento próprio em `docs/experiments/` quando for começar.

## Objetivos da lição

Ao final, você deve conseguir:

1. Explicar por que o modelo não guarda nada entre chamadas e quem, de fato, mantém a conversa.
2. Separar as camadas de contexto de uma requisição real: o que é sistema, o que é aplicação e o que é usuário.
3. Distinguir o contexto **disponível** (o que foi enviado) do contexto **utilizado** (o que influenciou a resposta).
4. Reconhecer context pollution e explicar por que mais informação pode piorar a resposta.
5. Explicar por que o tamanho da context window não garante compreensão nem recuperação em contextos longos.

---

## Parte A: conceitos

### A1. O modelo não lembra nada

**Explicação.** Uma chamada à API é *stateless* (sem estado): o modelo recebe uma requisição, gera uma resposta e esquece tudo. Não existe uma "sessão" guardada no servidor. Quando um chat parece lembrar da mensagem anterior, é porque **a aplicação reenviou** essa mensagem.

Uma requisição tem duas partes. Os nomes mudam de provedor para provedor, mas a ideia é a mesma:

| Parte | Gemini API (usada no Lab) | Anthropic API |
|---|---|---|
| Instruções gerais, fora da conversa | `system_instruction` | `system` |
| Lista de turnos | `contents` | `messages` |
| Papel de quem pergunta | `user` | `user` |
| Papel do modelo (o que ele respondeu antes) | `model` | `assistant` |

Nos exemplos abaixo, `system` e `assistant` são usados como nomes genéricos.

**Exemplo.** Uma conversa de três turnos, vista pelo modelo no terceiro turno:

```
system:    "Você é um assistente de um jogo de mundo aberto."
user:      "Qual é a rua principal da praia?"
assistant: "Ocean Drive."
user:      "E qual é a paralela a ela?"
```

O modelo só entende "ela" porque os turnos anteriores estão na requisição. Se a aplicação mandasse só a última mensagem, "ela" não teria referência.

Consequência prática: a cada turno, a requisição carrega o histórico inteiro de novo. O custo de uma conversa cresce a cada turno, mesmo que as mensagens novas sejam curtas.

**Exercícios de compreensão**

1. Se o modelo não lembra nada, onde fica guardado o histórico de um chat como o Claude.ai? Quem decide o que é reenviado?
2. Uma conversa tem 10 turnos, cada mensagem com cerca de 100 tokens. Aproximadamente quantos tokens de input a 10ª requisição envia? E a soma das 10 requisições?
3. A aplicação pode reescrever o histórico antes de reenviar, por exemplo trocando a resposta do `assistant` por outra. O modelo consegue perceber? Que usos (bons e ruins) isso permite?

### A2. Tokens e context window

**Explicação.** O modelo não lê letras nem palavras: ele lê **tokens**, pedaços de texto definidos por um *tokenizer*. Palavras comuns costumam virar um token; palavras raras, nomes próprios e textos em português costumam virar vários. Imagens também viram tokens.

A **context window** é o máximo de tokens que cabem numa requisição: input (system + messages) **mais** o output que o modelo vai gerar. Tudo que fica de fora da janela não existe para o modelo.

Tokens são também a unidade de **custo** e de **latência**: paga-se por token de input e por token de output (o output é mais caro), e mais input significa mais tempo até a primeira palavra da resposta.

Os limites e preços mudam por modelo e ao longo do tempo. Consulte sempre a documentação oficial e meça em vez de supor. A API oferece uma forma de **contar tokens antes de enviar**, que vamos usar no C1.

**Exemplo (ilustrativo, a divisão real depende do tokenizer).** "Ocean Drive" pode virar 2 tokens; "Avenida Beira-Mar" pode virar 5 ou 6. A mesma informação em línguas diferentes tem custos diferentes.

**Exercícios de compreensão**

1. Por que a context window inclui o output, e não só o input? O que acontece se o input ocupar quase toda a janela?
2. Você precisa reduzir o custo de um assistente. Cite duas partes da requisição que você mediria primeiro, e por quê.
3. Escreva uma frase que, na sua intuição, gaste muitos tokens para pouco significado. No C1 vamos conferir.

### A3. Camadas do contexto: sistema, aplicação e usuário

**Explicação.** "Contexto" não é um bloco único. Numa aplicação real, ele é montado em camadas, cada uma com um dono e um ritmo de mudança diferentes:

| Camada | Quem define | Muda quando | Exemplos |
|---|---|---|---|
| **Contexto de sistema** | quem constrói o produto | raramente, a cada versão | identidade do assistente, regras, formato de resposta, ferramentas disponíveis |
| **Contexto de aplicação** | o código da aplicação, a cada requisição | a cada chamada | histórico da conversa, documentos recuperados, resultados de ferramentas, estado do usuário, data atual |
| **Mensagem do usuário** | quem usa | a cada turno | a pergunta atual |

A distinção importa porque cada camada tem problemas próprios:

- o contexto de sistema precisa ser estável e curto, porque vai em **toda** requisição;
- o contexto de aplicação é onde mora a engenharia: **o que** buscar, **quanto** incluir, **em que ordem**;
- a mensagem do usuário é a única parte que você não controla, e pode até tentar contrariar as outras (*prompt injection*).

**Exemplo real: o Claude Code nesta sessão.** Quando você conversa com o Claude Code neste repositório, a requisição tem, entre outras coisas:

- **sistema:** as instruções do próprio Claude Code e a descrição das ferramentas;
- **aplicação:** seu `~/.claude/CLAUDE.md`, o `CLAUDE.md` do projeto, o índice de memória (`MEMORY.md`), o `git status`, a data de hoje e os arquivos lidos durante a conversa;
- **usuário:** a mensagem que você digitou.

O `CLAUDE.md` deste repositório é um pedaço de contexto que **você** escreveu e que a aplicação injeta em toda conversa.

**Exercícios de compreensão**

1. Num companion para um jogo de mundo aberto, classifique em sistema, aplicação ou usuário: (a) "responda em português"; (b) a rua onde o jogador está agora; (c) "onde fica a loja de armas mais próxima?"; (d) a lista de missões já concluídas.
2. Por que é arriscado colocar dados do usuário (por exemplo, o nome dele) no contexto de sistema em vez do contexto de aplicação?
3. Se o `CLAUDE.md` tiver 5.000 tokens, qual é o efeito disso em cada mensagem que você envia?

### A4. Como o contexto molda a resposta

**Explicação.** O modelo gera a resposta token a token, sempre a partir de **tudo** que está no contexto. Mudar o contexto muda a distribuição de respostas prováveis. Quatro alavancas principais:

- **Instruções:** o que fazer e como responder ("responda em JSON", "seja breve").
- **Exemplos (*few-shot*):** mostrar 2 ou 3 pares de pergunta e resposta costuma funcionar melhor que descrever o formato em palavras.
- **Ordem:** o que vem perto do fim (perto da pergunta) tende a pesar diferente do que vem no começo.
- **Conflito:** quando duas instruções se contradizem, o resultado fica imprevisível. O modelo não avisa; ele escolhe.

**Exemplo.** A mesma pergunta, "qual é a rua?", recebe respostas diferentes com estes system prompts:

- nenhum: uma frase explicativa;
- "Responda só com o nome da rua": `Ocean Drive`;
- "Responda só com o nome da rua" + um exemplo de JSON: `{"rua": "Ocean Drive"}`.

**Exercícios de compreensão**

1. Por que um exemplo concreto costuma funcionar melhor que uma descrição do formato? Pense em como você aprende uma API nova: pela especificação ou por um snippet?
2. O system prompt diz "responda em português", e o usuário escreve em inglês pedindo "answer in English". O que você espera que aconteça? Como você descobriria com certeza?
3. Dê um exemplo de duas instruções que **parecem** compatíveis mas entram em conflito num caso específico.

### A5. Contexto disponível vs contexto utilizado

**Explicação.** Estar no contexto não significa ser usado. O contexto **disponível** é tudo que foi enviado; o contexto **utilizado** é a parte que de fato influenciou a resposta. Os dois podem ser muito diferentes.

Uma intuição simplificada do mecanismo: na *self-attention* (atenção), cada token, ao ser processado, distribui "peso" entre os outros tokens do contexto. Esse peso é limitado e é dividido: quanto mais tokens competem, menos sobra para cada um. Uma informação pode estar presente e mesmo assim receber pouco peso. A matemática da atenção fica para depois; por agora, basta a ideia de **peso dividido entre candidatos**.

Como observar o contexto utilizado, já que não dá para ver os pesos internos por uma API:

- **Ablação:** remover um pedaço e ver se a resposta muda. Se não muda, aquele pedaço provavelmente não foi usado (ou era redundante).
- **Pedir citação:** pedir que o modelo indique o trecho que sustenta a resposta. Ajuda, mas não é prova: o modelo pode citar um trecho que não usou de verdade.
- **Plantar informação:** colocar um fato que só existe no contexto e ver se a resposta depende dele.

**Exemplo.** Você envia 10 documentos e pergunta algo que só o documento 7 responde. A resposta está correta. Isso não prova que o modelo leu o documento 7: ele pode ter respondido pelo que aprendeu no treinamento. Para saber, rode de novo **sem** o documento 7.

**Exercícios de compreensão**

1. Por que "a resposta está certa" não prova que o modelo usou o documento enviado? Como a ablação resolve isso?
2. O modelo citou o trecho X como fonte. Que experimento simples mostraria se ele realmente usou X?
3. Na intuição do "peso dividido", o que você espera que aconteça com um fato importante se você triplicar o texto ao redor dele?

### A6. Context pollution: quando informação demais atrapalha

**Explicação.** *Context pollution* (poluição de contexto) é a presença de informação que não ajuda e atrapalha. Os tipos mais comuns:

- **Irrelevante:** texto sem relação com a pergunta. Gasta tokens e dilui o peso do que importa.
- **Distrator:** texto **parecido** com a resposta certa, mas errado. É o pior tipo, porque compete diretamente com a informação correta.
- **Desatualizado ou contraditório:** duas versões do mesmo fato, por exemplo "status: planejado" num trecho e "status: concluído" em outro.
- **Ruído acumulado:** numa conversa longa, tentativas erradas, mensagens de erro e caminhos abandonados ficam no histórico e continuam influenciando.

A pergunta-chave do context engineering não é "o que eu posso incluir?", mas "o que eu **preciso** incluir?".

**Exemplo.** Um assistente responde "qual o status do E01-A?" usando a documentação do Lab. Se o contexto tiver o `ROADMAP.md` atual e uma cópia antiga dele, o modelo pode responder com qualquer uma das duas versões, e com a mesma confiança.

**Exercícios de compreensão**

1. Classifique como irrelevante, distrator ou desatualizado: (a) a licença MIT do projeto, numa pergunta sobre o E02; (b) a descrição do E02 numa pergunta sobre o E03; (c) uma versão antiga do roadmap.
2. Por que um distrator costuma ser pior que um texto irrelevante do mesmo tamanho?
3. Numa conversa longa de debugging com um assistente, que tipo de poluição se acumula? O que você faria para limpar o contexto sem perder o que importa?

### A7. Context window vs capacidade real

**Explicação.** O tamanho da context window diz **quanto cabe**, não **quanto é bem usado**. Três fenômenos conhecidos:

- **Lost in the middle:** em vários modelos, informação no começo ou no fim do contexto é recuperada melhor que informação no meio (Liu et al., 2023, "Lost in the Middle"). Modelos mais novos melhoraram, mas o efeito precisa ser medido, não suposto.
- **Context rot:** termo usado na área para a queda de qualidade conforme o contexto cresce, mesmo bem abaixo do limite da janela.
- **Tarefa importa:** achar uma frase literal (*needle in a haystack*) é a tarefa mais fácil. Tarefas que exigem juntar informações espalhadas (*multi-hop*), comparar ou contar degradam bem mais cedo.

Por isso, um modelo que "aceita" um contexto enorme não substitui a etapa de **selecionar** o que entra. É daqui que vêm as técnicas da Lição 2.

**Exemplo.** "Em qual arquivo está a regra sobre imagens do jogo?" é uma busca literal: a frase existe no texto. "Quais regras do Lab seriam violadas se um script copiasse screenshots para `datasets/`?" exige juntar trechos de três arquivos diferentes. A segunda tende a falhar primeiro quando o contexto cresce.

**Exercícios de compreensão**

1. Por que um teste *needle in a haystack* com 100 % de acerto não garante que o modelo vai bem em contextos longos?
2. Se a posição importa, onde você colocaria a informação mais importante numa requisição longa? E a pergunta?
3. Um filtro determinístico (por exemplo, buscar uma palavra com `grep`) acha a frase literal com 100 % de acerto e custo zero. Em que tipo de pergunta ele deixa de servir, e o modelo passa a ser necessário?

### A8. Context engineering: juntando tudo

**Explicação.** *Context engineering* é a disciplina de decidir, a cada requisição, **o que** entra no contexto, **em que ordem**, **em que formato** e **o que fica de fora**. *Prompt engineering* cuida da redação das instruções; context engineering cuida da montagem inteira: instruções, dados, histórico e resultados de ferramentas.

Técnicas que aparecem nesta lição e na próxima:

- **Seleção:** incluir só o relevante (filtros, busca, recuperação).
- **Ordenação:** instruções estáveis no começo, dados no meio, pergunta no fim.
- **Formatação:** delimitar partes com marcadores claros (por exemplo, tags XML) para o modelo saber onde cada uma começa e termina.
- **Compressão:** resumir o que é longo e já foi processado (Lição 2).
- **Cache (*prompt caching*):** reaproveitar um prefixo repetido entre requisições, o que reduz custo e latência. Funciona melhor quando a parte estável vem primeiro, o que reforça a ordenação.

**Aplicações reais**

- **Copilotos de código:** escolhem quais arquivos abertos e trechos do projeto entram no contexto.
- **Claude Code:** `CLAUDE.md`, memória e compactação automática de conversas longas.
- **Assistentes com documentos:** decidem quais trechos de um PDF enviar para cada pergunta.

**Exercícios de compreensão**

1. Desenhe (em texto) a requisição ideal de um companion de jogo que responde "onde estou e o que tem por perto?". Marque cada parte como sistema, aplicação ou usuário e justifique a ordem.
2. Qual técnica da lista resolve cada problema dos módulos A6 e A7?
3. Por que o prompt caching e a ordenação "estável primeiro" se reforçam?

---

## Parte B: experimentos planejados

Cada experimento testa uma hipótese da Parte A e compara com um baseline. O desenho detalhado (tamanhos, número de repetições, critério de sucesso) é definido no documento do experimento, **antes** de rodar.

**Corpus:** a documentação do próprio Lab (`docs/`, `README.md`, `CLAUDE.md`), com cerca de 4.300 palavras (estimativa: ~6 mil tokens), mais texto sintético quando faltar volume. Nenhum dado de outros projetos.

| ID | Pergunta | Módulos | Baseline | Métrica |
|---|---|---|---|---|
| U01-C1 | Como o custo de uma conversa cresce a cada turno? | A1, A2 | — (observação) | tokens de input por turno e acumulado numa conversa de 20 turnos, usando a contagem de tokens da API |
| U01-C2 | Quanto cada camada de contexto muda a resposta? | A3, A4, A5 | requisição só com a pergunta | mudança na resposta ao adicionar e remover (ablação) system prompt, exemplos e documentos |
| U01-C3 | O modelo acha um fato plantado conforme o contexto cresce e ganha distratores? | A5, A6, A7 | busca determinística em Python (100 % na busca literal, custo zero) | acurácia por posição (início/meio/fim), por tamanho do contexto e com/sem distratores; custo por pergunta |
| U01-C4 | Uma regra dada no começo da conversa ainda é seguida 30 turnos depois? | A4, A6, A7 | regra repetida no system prompt | taxa de adesão à regra por turno |

**Hipóteses iniciais (a revisar antes de cada experimento)**

- **C1:** o total de tokens de input cresce de forma quadrática com o número de turnos, porque cada turno reenvia todos os anteriores.
- **C2:** adicionar documentos irrelevantes não muda a resposta numa pergunta simples, mas muda numa pergunta ambígua.
- **C3:** a busca literal fica perto de 100 % em qualquer tamanho; com distratores e com perguntas que exigem juntar trechos, a acurácia cai, e mais no meio do contexto.
- **C4:** a regra só no primeiro turno é esquecida aos poucos; repetida no system prompt, ela se mantém.

**Limitações já conhecidas**

- O corpus do Lab é pequeno. Contextos grandes no C3 vão depender de texto sintético, que pode ser mais fácil ou mais difícil que texto real.
- Os resultados valem para o modelo e a data testados. Outro modelo pode se comportar diferente.

---

## Critério de conclusão

- Todos os exercícios da Parte A respondidos com minhas palavras e discutidos.
- Os quatro experimentos rodados, com documento em `docs/experiments/` e resultados agregados.
- Verificação de compreensão abaixo concluída.

## Verificação de compreensão

Proporcional à atividade ([ADR 0003](../decisions/0003-exercicios-e-verificacao-de-compreensao.md)). Marque "não se aplica" com o motivo quando for o caso.

- **Explicar:** sem consultar este documento, a diferença entre contexto disponível e utilizado, e por que a context window não mede capacidade real.
- **Prever:** antes de rodar o C3, prever em que posição e em que tamanho de contexto a acurácia cai primeiro.
- **Modificar:** reescrever a requisição do exercício 1 do módulo A8 aplicando o que os experimentos mostraram.
- **Defender:** justificar, contra a alternativa "mandar tudo no contexto", a montagem de contexto escolhida.

## Termos para o glossário

Entram em `docs/GLOSSARY.md` com minhas palavras ao concluir a lição: stateless, context window, contexto de sistema, contexto de aplicação, few-shot, self-attention (intuição), contexto disponível vs utilizado, ablação, context pollution, distrator, lost in the middle, context rot, needle in a haystack, multi-hop, context engineering, prompt caching. O termo "Token" deixa de ser "(a aprofundar)".

## Aprendizados

A preencher durante a lição.
