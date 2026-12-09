# Glossário

Conceitos técnicos do laboratório, explicados em português. Os termos ficam em inglês porque é assim que aparecem na documentação e no código.

Os itens marcados **(a aprofundar)** são definições iniciais. Eles serão reescritos, com minhas palavras, depois do experimento que os usa.

## Fundamentos

**API (Application Programming Interface)**: forma de um programa conversar com outro. Aqui, enviamos uma requisição HTTP para a Gemini API (Google) com texto e imagem e recebemos a resposta do modelo.

**SDK (Software Development Kit)**: biblioteca oficial que facilita usar uma API. Ela cuida de autenticação, formato das requisições e erros.

**Free tier**: faixa gratuita de uso de uma API, com limites (por exemplo, pedidos por minuto e por dia). Passar do limite gera erro `429`, não cobrança.

**Rate limit**: limite de quantos pedidos uma API aceita num intervalo de tempo.

**Token**: pedaço de texto (ou de imagem) que o modelo processa. O custo e o limite de tamanho das chamadas são medidos em tokens. **(a aprofundar no E01-A)**

**Structured output**: pedir ao modelo uma resposta num formato definido, como JSON com campos fixos, em vez de texto livre. Facilita usar a resposta no código e validar se está correta. **(a aprofundar no E01-A)**

## Visão

**Computer Vision (CV) clássica**: técnicas de visão que não aprendem com dados, como detectar círculos, contornos e cores com regras. Exemplo: o detector de minimapa do GTA VI Companion, feito com OpenCV.

**OCR (Optical Character Recognition)**: extrair texto de uma imagem. O baseline do Lab é o Apple Vision, OCR que roda localmente no macOS.

**VLM (Vision-Language Model)**: modelo que recebe imagem e texto e responde em texto. Dá para perguntar "qual rua aparece nesta tela?". **(a aprofundar no E01-A)**

**Multimodal**: modelo ou entrada que mistura tipos de dado, como texto e imagem juntos.

## Avaliação

**Baseline**: método de referência para comparar um resultado novo. Sem baseline, "80 % de acerto" não diz se é bom ou ruim.

**Golden set**: conjunto pequeno de exemplos com a resposta correta conferida à mão. Serve de régua para medir qualquer método. **(a aprofundar no E01-B)**

**Ground truth**: a resposta correta de um exemplo, usada para medir acerto.

**Acurácia (accuracy)**: proporção de respostas corretas sobre o total.

**Latência**: tempo entre enviar a pergunta e receber a resposta.

## Embeddings (E03)

**Embedding**: lista de números (vetor) que representa o significado de um texto ou imagem. Coisas parecidas ficam com vetores próximos. **(a aprofundar no E03)**

**Similaridade de cosseno**: medida de quanto dois vetores apontam na mesma direção. Vai de -1 a 1; quanto mais perto de 1, mais parecidos.

**Nearest neighbor**: dado um exemplo novo, encontrar o exemplo conhecido mais parecido e usar o rótulo dele.

**Data leakage**: quando informação dos dados de teste "vaza" para o treino ou a referência, inflando o resultado. Exemplo: avaliar com um frame quase idêntico a outro que já está na base de referência.
