# Roadmap: trilha de aprendizado

> Atualizado em 2026-12-08. Status: **ideia** · **planejado** · **em andamento** · **concluído** · **abandonado**.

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
| 7 | Integrações, Tool Calling e Agents | tools/functions, conectores, plugins, autenticação, permissões e o modelo escolhendo e chamando ferramentas | U02-C1 |
| 8 | Multi-Agent | só se os experimentos anteriores mostrarem necessidade | — |

Ordem de execução: **E01-A → U01-L1 → E01-B → U01-L2 → E02/E03.** A unidade U01 foi intercalada pelo [ADR 0002](decisions/0002-unidades-de-aprendizado.md).

**Fora do escopo por enquanto:** treinamento e fine-tuning de modelos (o hardware não comporta) e frameworks de abstração como LangChain.

## Unidades de aprendizado

Uma unidade tem uma parte conceitual (explicações, exemplos e exercícios, sem código) antes dos experimentos. Formato definido no [ADR 0002](decisions/0002-unidades-de-aprendizado.md).

### U01: Contexto e Memória em Sistemas de IA (planejado)

- **Objetivo:** entender como contexto e memória funcionam em assistentes e agentes, o que resolvem, quanto custam e onde falham.
- **Corpus:** documentação do próprio Lab, mais texto sintético quando faltar volume. Sem dados de outros projetos.
- **Lição 1, Context Engineering** (planejado, depois do E01-A): [units/U01-L1-contexto.md](units/U01-L1-contexto.md)
- **Lição 2, Memory Engineering** (ideia, depois do E01-B): investigar quando summarization, memória persistente, embeddings e RAG resolvem um problema real e quando não são necessários. Documento criado só ao começar a lição.

### U02: Integrações e ferramentas (planejado, depois de E03)

- **Objetivo:** entender como aplicações de IA acessam serviços externos e distinguir conceitos que parecem iguais, mas ocupam camadas diferentes.
- **Conteúdo:** tools/functions (operações que o modelo pode solicitar), connectors (integrações/adaptadores que dão acesso a serviços e dados), plugins (pacotes de integração ou workflows; o significado varia conforme a plataforma) e a relação entre essas peças. Separar também a decisão do modelo, a execução pela aplicação e as permissões/autorização do serviço externo.
- **Exercício prático U02-C1:** usar o conector do GitHub como estudo de caso para consultar um repositório, identificar quais ações são leitura ou escrita e mapear o caminho entre pedido do usuário, ferramenta disponível, conector, API do GitHub e resultado. Comparar com uma tool/function implementada diretamente pela aplicação e com um plugin que empacota um workflow.
- **Pergunta central:** o que exatamente o modelo invoca, quem executa a ação e onde ficam autenticação, autorização e limites de acesso?
- **Escopo:** exercício conceitual e de observação primeiro; não criar integração própria nem conceder permissões adicionais sem necessidade.

## Experimentos

### E01-A: Primeira integração com um VLM (planejado)

- **Pergunta:** como uma imagem chega a um modelo multimodal, e como interpretar e validar a resposta?
- **O que construir:** um script que recebe uma imagem, envia para um VLM pela Anthropic API, faz uma pergunta e recebe JSON estruturado e validado.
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
