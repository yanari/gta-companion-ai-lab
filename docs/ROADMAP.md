# Roadmap: trilha de aprendizado

> Atualizado em 2026-12-08. Status: **ideia** · **planejado** · **em andamento** · **concluído** · **abandonado**.

## Trilha

Cada etapa usa o que a anterior ensinou. A ordem pode mudar se um experimento mostrar outra necessidade.

| # | Etapa | O que aprender | Experimentos |
|---|---|---|---|
| 1 | Fundamentos | Python moderno, uv, pytest, chamada de API, structured output | E01-A |
| 2 | Avaliação | golden set, baseline, métricas (acurácia, latência, custo) | E01-B |
| 3 | Visão | VLM vs Computer Vision clássica, modelo local vs API | E01-B, E02 |
| 4 | Embeddings e Vector Search | representação vetorial, similaridade, nearest neighbor, data leakage | E03 |
| 5 | RAG | recuperação de informação, respostas com fonte | a definir |
| 6 | Tool Calling e Agents | modelo escolhendo e chamando funções | a definir |
| 7 | Memory e Multi-Agent | só se os experimentos anteriores mostrarem necessidade | — |

**Fora do escopo por enquanto:** treinamento e fine-tuning de modelos (o hardware não comporta) e frameworks de abstração como LangChain.

## Experimentos

### E01-A: Primeira integração com um VLM (planejado)

- **Pergunta:** como uma imagem chega a um modelo multimodal, e como interpretar e validar a resposta?
- **O que construir:** um script que recebe uma imagem, envia para um VLM pela Anthropic API, faz uma pergunta e recebe JSON estruturado e validado.
- **Fora do escopo:** avaliação com dataset.
- Documento: [experiments/E01-banner-vlm.md](experiments/E01-banner-vlm.md)

### E01-B: VLM vs Apple Vision OCR (planejado, só depois do E01-A)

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
- **RAG:** exige montar antes um corpus com fontes legítimas. As 12 descobertas do projeto antigo são poucas para a busca ser um problema interessante.
