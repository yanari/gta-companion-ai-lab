# Visão

> Documento vivo. Criado em 2026-12-08.

## Em uma frase

Um laboratório para aprender quando a Inteligência Artificial resolve melhor um problema de jogo, e quando não resolve, sempre comparando com um baseline.

## Por que este laboratório existe

1. **Aprender AI Engineering construindo.** Entender como os sistemas funcionam por dentro, não só integrar uma API.
2. **Ter critério de engenharia.** Saber escolher entre IA e métodos tradicionais olhando para precisão, custo e latência.
3. **Formar um portfólio.** Mostrar capacidade de pesquisar, medir, decidir e documentar.

## Perguntas que guiam o laboratório

- Quando um VLM interpreta uma imagem melhor que um OCR tradicional?
- Quais são os limites dos modelos multimodais?
- Quando embeddings conseguem identificar imagens parecidas?
- Quando RAG realmente agrega valor?
- Quando um agente é necessário, e quando código convencional resolve melhor?
- Como equilibrar precisão, custo e latência?

## Princípios

1. **Pergunta antes de tecnologia.** Todo experimento começa com uma pergunta técnica e uma hipótese, nunca com "vamos usar X".
2. **Sempre há um baseline.** Um resultado de IA só tem significado comparado a outra coisa: um método clássico, outro modelo, um chute aleatório.
3. **Medir é obrigatório.** Critérios de avaliação são definidos antes de rodar o experimento.
4. **Resultado negativo também é resultado.** "O VLM perdeu para o OCR" é um aprendizado válido e fica documentado.
5. **Fundamentos antes de complexidade.** SDKs oficiais antes de frameworks; numpy antes de banco vetorial; código direto antes de agente.
6. **Pequeno e verificável.** Cada experimento cabe em poucas sessões de trabalho.
7. **Entender antes de avançar.** Uma etapa só termina quando eu consigo explicar e modificar o que foi feito.

## Relação com o GTA VI Companion

O GTA VI Companion é um projeto anterior, com um pipeline de visão clássica já validado com o jogo. Para o Lab ele é:

- **fonte de dados**: screenshots e observações, lidas sem cópia;
- **baseline**: OCR com Apple Vision e detecção do minimapa com OpenCV;
- **fonte de problemas**: limitações já documentadas, como a direção do jogador com ruído e a falta de um mapa de referência.

O Lab não continua o produto, não herda o roadmap dele e não depende das decisões dele.

## Restrições

- MacBook Air M2 com 8 GB de RAM: modelos grandes rodam via API; localmente, só modelos pequenos.
- Sem treinamento ou fine-tuning de modelos, pelo menos no início.
- Repositório público: nenhum material do jogo, nenhuma credencial.

## Como saber se está dando certo

- Cada experimento concluído tem um documento com pergunta, hipótese, métricas e aprendizados.
- Consigo explicar com minhas palavras os conceitos do glossário.
- Consigo modificar um experimento sem ajuda (por exemplo, trocar o modelo ou a métrica).
