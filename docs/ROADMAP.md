# Roadmap: trilha de aprendizado

> Atualizado em 2026-12-10. Status: **ideia** · **planejado** · **em andamento** · **concluído** · **abandonado**.

## Trilha

Cada etapa usa o que a anterior ensinou. A ordem pode mudar se um experimento mostrar outra necessidade.

| # | Etapa | O que aprender | Experimentos |
|---|---|---|---|
| 1 | Fundamentos | Python moderno, uv, pytest, chamada de API, structured output | E01-A |
| 2 | Contexto | como o contexto chega ao modelo, tokens, context window, context engineering | U01-L1 |
| 3 | Avaliação | golden set, baseline, métricas (acurácia, latência, custo) | E01-B |
| 4 | Memória e recuperação | contexto vs memória, summarization, embeddings, RAG, memória persistente, como alternativas investigadas | U01-L2 |
| 5 | Visão | VLM vs Computer Vision clássica, modelo local vs API | E01-B, E02 |
| 6 | Embeddings de imagem e Vector Search | image embeddings, similaridade, nearest neighbor, data leakage | E03 |
| 7 | Integrações e ferramentas | tools/functions, conectores, plugins, autenticação e permissões | U02-L1 (U02-C1) |
| 8 | Tool Calling e Single Agent | modelo escolhendo e chamando funções; o loop de um agente | U02-L2 |
| 9 | Multi-Agent Systems | quando dividir o trabalho entre agentes se justifica | U02-L3 |

Ordem de execução: **E01-A → U01-L1 → E01-B → U01-L2 → E02/E03 → U02.** A U01 foi intercalada pelo [ADR 0002](decisions/0002-unidades-de-aprendizado.md); a U02 substitui as antigas etapas 7 e 8 pelo [ADR 0003](decisions/0003-exercicios-e-verificacao-de-compreensao.md), com a lição de integrações (commit 4cc49b7) como primeira lição.

**Pré-requisitos curtos:** MX-01 e MX-04 (~45 min) antes do E01-A. Os demais exercícios não bloqueiam experimentos (ver [Exercícios](#exercícios)).

**Fora do escopo por enquanto:** treinamento e fine-tuning de modelos (o hardware não comporta) e frameworks de abstração como LangChain.

## Unidades de aprendizado

Uma unidade tem uma parte conceitual (explicações, exemplos e exercícios, sem código) antes dos experimentos. Formato definido no [ADR 0002](decisions/0002-unidades-de-aprendizado.md).

### U01: Contexto e Memória em Sistemas de IA (planejado)

- **Objetivo:** entender como contexto e memória funcionam em assistentes e agentes, o que resolvem, quanto custam e onde falham.
- **Corpus:** documentação do próprio Lab, mais texto sintético quando faltar volume. Sem dados de outros projetos.
- **Lição 1, Context Engineering** (planejado, depois do E01-A): [units/U01-L1-contexto.md](units/U01-L1-contexto.md)
- **Lição 2, Memory Engineering** (ideia, depois do E01-B): investigar quando summarization, memória persistente, embeddings e RAG resolvem um problema real e quando não são necessários. Documento criado só ao começar a lição.

### U02: Integrações, ferramentas e agentes (ideia)

- **Objetivo:** entender como aplicações de IA acessam serviços externos, quando um modelo deve agir (chamar ferramentas, decidir passos) e quando vários agentes se justificam no lugar de um só.
- **Pré-requisitos:** chamada de API (E01-A), avaliação (E01-B), contexto (U01-L1) e memória e contexto compartilhado (U01-L2). A L1 pode começar depois do E03.
- **Lição 1, Integrações e ferramentas** (planejado, depois do E03): distinguir conceitos que parecem iguais, mas ocupam camadas diferentes.
  - **Conteúdo:** tools/functions (operações que o modelo pode solicitar), connectors (integrações/adaptadores que dão acesso a serviços e dados), plugins (pacotes de integração ou workflows; o significado varia conforme a plataforma) e a relação entre essas peças. Separar também a decisão do modelo, a execução pela aplicação e as permissões/autorização do serviço externo.
  - **Exercício prático U02-C1:** usar o conector do GitHub como estudo de caso para consultar um repositório, identificar quais ações são leitura ou escrita e mapear o caminho entre pedido do usuário, ferramenta disponível, conector, API do GitHub e resultado. Comparar com uma tool/function implementada diretamente pela aplicação e com um plugin que empacota um workflow.
  - **Pergunta central:** o que exatamente o modelo invoca, quem executa a ação e onde ficam autenticação, autorização e limites de acesso?
  - **Escopo:** exercício conceitual e de observação primeiro; não criar integração própria nem conceder permissões adicionais sem necessidade.
- **Lição 2, Tool Calling e Single Agent** (ideia): tool calling, o loop de um agente, quando código convencional resolve melhor.
- **Lição 3, Multi-Agent Systems** (ideia): single-agent vs multi-agent; padrões de arquitetura; orquestração, delegação e handoffs; comunicação e compartilhamento de contexto; agentes especializados vs generalistas; coordenação, conflitos e falhas; custo, latência e avaliação; quando a arquitetura multi-agent se justifica.
  - **Conteúdo conceitual garantido; implementação condicional** a uma justificativa experimental.
  - **Estudo de caso:** o fluxo ChatGPT (tutora) + Claude Code (implementação). Ele **não** é tratado de saída como arquitetura multi-agent: a pergunta é onde ele se encaixa entre colaboração entre ferramentas, agentes individuais e sistemas multi-agent.
  - **Experimento candidato:** o mesmo problema (revisar um diff do Lab contra as regras do `CLAUDE.md`, com violações plantadas) resolvido por um agente único e por um orquestrador com revisores especialistas. Métricas: violações encontradas, falsos alarmes, tokens, latência e custo.
- Documentos criados só ao começar cada lição.

## Exercícios

Micro-exercícios (`MX`, 10–30 min) e desafios práticos (`DS`, 30–90 min) derivados de dificuldades reais do Lab. Fichas e regras em [exercises/README.md](exercises/README.md).

| Momento | Exercícios |
|---|---|
| Pré-requisito do E01-A | MX-01, MX-04 |
| Durante o E01-A | DS-01, DS-02, DS-03 |
| Depois do E01-A | MX-05 |
| Antes do E01-B | MX-06, DS-04, DS-05 (este pode ser absorvido pelo E01-B) |
| Depois da U01-L2, antes do E02 | MX-07 |
| Depois da U01-L1 (trilha de avaliação) | DS-06 |
| Trilha independente | MX-02, MX-03 |

## Experimentos

### E01-A: Primeira integração com um VLM (planejado)

- **Pergunta:** como uma imagem chega a um modelo multimodal, e como interpretar e validar a resposta?
- **O que construir:** um script que recebe uma imagem, envia para um VLM pela Gemini API (free tier, [ADR 0004](decisions/0004-gemini-free-tier-como-primeiro-provedor.md)), faz uma pergunta e recebe JSON estruturado e validado.
- **Fora do escopo:** avaliação com dataset.
- Documento: [experiments/E01-banner-vlm.md](experiments/E01-banner-vlm.md)

### E01-B: VLM vs Apple Vision OCR (planejado, depois do E01-A e da U01-L1)

- **Pergunta:** um VLM lê o nome da rua no banner melhor que o OCR tradicional?
- **O que construir:** golden set com cerca de 50 imagens rotuladas à mão, comparação com o baseline do Apple Vision, relatório com acerto, latência e custo.
- Documento: [experiments/E01-banner-vlm.md](experiments/E01-banner-vlm.md)

### E02: Interpretação visual do estado do jogo (ideia)

- **Pergunta:** um VLM distingue o minimapa do mapa de pausa e estima a direção da câmera?
- **Hipótese inicial:** o VLM acerta o estado da interface, mas erra o ângulo. Raciocínio espacial fino é um ponto fraco conhecido desses modelos.
- **Também investigar:** modelo via API vs modelo local pequeno (quantizado, cabendo em 8 GB).
- **Baseline:** detector OpenCV do GTA VI Companion (direção da câmera detectada em 95,7 % dos frames).

### E03: Reconhecimento de localização por similaridade (ideia)

- **Pergunta:** dá para reconhecer uma rua ou região pela similaridade entre screenshots?
- **Conceitos:** image embeddings, CLIP/SigLIP, similaridade de cosseno, nearest neighbor, vector search, data leakage.
- **Cuidado central:** frames consecutivos são quase idênticos. Se o teste tiver frames da mesma sessão que o treino, a acurácia sai inflada. A separação precisa ser por sessão ou por trecho.
- **Começo:** busca com numpy; banco vetorial só se o numpy não bastar.

## Ideias para depois (não priorizadas)

- **Cascata:** a CV clássica responde primeiro e o VLM só é chamado quando a confiança é baixa. Estuda a troca entre custo e precisão.
- **Harness de avaliação compartilhado:** extrair para `lab/` quando três experimentos repetirem o mesmo código de avaliação.
- **RAG sobre dados do jogo:** exige um corpus com fontes legítimas. As 12 descobertas do projeto antigo são poucas para a busca ser um problema interessante. A U01-L2 estuda RAG antes, com a documentação do Lab como corpus.
