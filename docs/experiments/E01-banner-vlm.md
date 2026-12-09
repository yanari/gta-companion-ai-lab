# E01: Leitura de banners de rua com VLM

- Status: planejado
- Etapas da trilha: 1 (Fundamentos), 2 (Avaliação) e 3 (Visão)
- Código: `experiments/e01_banner_vlm/` (ainda não criado)
- Datas: início — · fim —

O experimento tem duas etapas, feitas **uma de cada vez**. O E01-B só começa depois que o E01-A estiver concluído e entendido.

## 1. Problema investigado

Quando o jogador entra numa rua, o GTA VI mostra um banner com o nome dela perto do minimapa. O GTA VI Companion lê esse banner com Apple Vision OCR, mas depende de um recorte fixo da tela, de esperar a interface certa (minimapa visível) e de confirmar a leitura duas vezes. A pergunta é se um VLM, que "entende" a imagem inteira, faz isso de forma mais simples ou mais precisa.

## 2. Pergunta e hipótese

- **Pergunta:** um Vision-Language Model consegue identificar o nome de uma rua numa screenshot do GTA VI?
- **Hipótese inicial:** sim, com acurácia próxima à do OCR, mas com latência e custo muito maiores. A vantagem do VLM estaria em distinguir o banner de outros textos na tela (por exemplo, rótulos do mapa de pausa) sem regras manuais. Esta hipótese será revista antes do E01-B.

---

## E01-A: Primeira integração com um VLM

**Objetivo:** entender como uma imagem chega a um modelo multimodal e como interpretar a resposta.

**Escopo:**
- receber uma imagem;
- enviar para um VLM pela Gemini API, no free tier (ADR 0004);
- fazer uma pergunta sobre o conteúdo visual;
- receber uma resposta estruturada em JSON;
- validar essa resposta;
- mostrar o resultado de forma simples.

**Fora do escopo:** avaliação com dataset, métricas e comparação com OCR.

**Conceitos a aprender:**
- o que é um VLM;
- como funciona uma entrada multimodal;
- como imagens são enviadas para modelos (formato, tamanho, tokens);
- como funciona uma API de IA (requisição, resposta, autenticação, erros);
- structured output;
- validação de respostas estruturadas.

**Decisões a tomar na sessão** (com explicação antes):
- como enviar a imagem (base64 ou outro formato);
- como obter JSON (instrução no prompt, tool use ou outro mecanismo da API);
- como validar o JSON (validação manual ou com uma biblioteca);
- qual modelo usar na primeira chamada;
- como testar sem gastar a cota do free tier (ver DS-03);
- como respeitar o limite de pedidos por minuto.

**Critério de conclusão:** o script funciona com uma imagem real, e eu consigo explicar cada parte dele e alterar a pergunta e o formato da resposta sozinha.

---

## E01-B: VLM vs Apple Vision OCR

Começa só depois do E01-A.

**Plano inicial:**
- construir um golden set com cerca de 50 imagens rotuladas à mão (rótulos em `datasets/`, imagens lidas de `GTA_COMPANION_DATA_DIR`);
- incluir casos difíceis: sem banner, mapa de pausa, rota de GPS ativa;
- comparar a leitura do VLM com o baseline do Apple Vision;
- medir taxa de acerto, latência e custo. No free tier o custo em dinheiro é zero, então medir **tokens por imagem** e calcular quanto custaria na tabela paga;
- gerar um relatório com resultados, limitações e possíveis melhorias.

**A definir antes de rodar:** como comparar nomes (exato ou normalizado), critério de sucesso e quais modelos comparar.

---

## 3–9. Conceitos, metodologia, resultados, limitações, aprendizados, próximas perguntas

A preencher durante o experimento (ver `TEMPLATE.md`).
