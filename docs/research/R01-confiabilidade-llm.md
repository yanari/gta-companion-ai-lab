# R01 — Confiabilidade factual em modelos de linguagem

- Status: pesquisa inicial
- Identificador: R01 (trilha exploratória; não é um E04 da trilha de gameplay)
- Data de abertura: 2026-12-10

## 1. Problema

Modelos de linguagem podem produzir respostas fluentes e convincentes que contêm afirmações falsas, não sustentadas pelas evidências disponíveis ou apresentadas com certeza excessiva. Um sistema útil precisa fazer mais do que gerar texto plausível: precisa distinguir o que sabe, o que consegue sustentar e quando deve admitir que a informação é insuficiente.

O termo **alucinação** é usado de formas diferentes na literatura. Nesta pesquisa, não será tratado como uma única classe de erro. Vamos separar:

- **Erro factual:** uma afirmação contradiz o ground truth (a referência verificada).
- **Afirmação não sustentada:** as evidências fornecidas não justificam a afirmação, mesmo que ela possa ser verdadeira no mundo.
- **Abstenção:** o sistema sinaliza que não tem base suficiente para responder.
- **Falsa segurança:** o sistema apresenta uma afirmação como certa sem suporte adequado.

## 2. Pergunta de pesquisa

**A verificação explícita de evidências por afirmação melhora a confiabilidade factual das respostas de um LLM, em comparação com uma resposta direta e com instruções de cautela no prompt?**

A pergunta é deliberadamente comparativa. Não pressupõe que a verificação funcione, nem que mais abstenções sejam sempre melhores.

## 3. Hipóteses provisórias

- **H1 — Prompt:** instruções explícitas para separar fatos de inferências e admitir falta de informação podem reduzir afirmações não sustentadas em relação ao baseline.
- **H2 — Verificação:** decompor uma resposta em afirmações e compará-las com um conjunto de evidências pode aumentar a proporção de afirmações corretamente classificadas como sustentadas, não sustentadas ou indeterminadas.
- **H3 — Trade-off:** melhorias de confiabilidade podem vir acompanhadas de maior latência, custo ou abstenções desnecessárias.

As hipóteses serão revisadas depois de fechar o protocolo; não são resultados antecipados.

## 4. Estratégias a comparar

1. **Baseline:** o modelo responde à pergunta sem instruções especiais de confiabilidade.
2. **Prompt de cautela:** o modelo recebe instruções para não inventar, separar fato de inferência e declarar quando não há informação suficiente.
3. **Verificação baseada em evidências:** a resposta é dividida em afirmações atômicas; cada afirmação é comparada com um conjunto de evidências e classificada como SUPPORTED, UNSUPPORTED ou UNDECIDABLE.

A terceira estratégia é um pipeline, não apenas um prompt. O gerador e o verificador devem ser avaliados separadamente para não confundir erro de geração com erro de verificação.

## 5. O que a pesquisa não pretende provar

- Que existe um detector universal de alucinações.
- Que uma segunda chamada ao mesmo LLM constitui ground truth independente.
- Que citar uma fonte torna automaticamente uma afirmação correta.
- Que abster-se sempre é preferível a responder.
- Que um resultado de um modelo, conjunto de perguntas ou provedor vale para todos os LLMs.

## 6. Revisão bibliográfica inicial

A seleção abaixo orienta o desenho do estudo; não substitui uma revisão sistemática.

### FactBench — ACL 2025

[FactBench: A Benchmark for Factuality Evaluation of Large Language Models](https://aclanthology.org/2025.acl-long.1587/)

Apresenta um benchmark e o pipeline VERIFY. A ideia relevante para R01 é avaliar unidades de conteúdo em relação a evidências, em vez de tratar a resposta inteira como um bloco. O trabalho também motiva comparar avaliações automáticas com julgamento humano.

**Como usar:** estudar a decomposição em afirmações e as categorias de suporte. Não copiar o benchmark inteiro para um piloto pequeno.

### Factuality of Large Language Models: A Survey — EMNLP 2024

[Artigo](https://aclanthology.org/2024.emnlp-main.1088/)

Revisão de definições, causas e métodos de avaliação de factualidade. Ajuda a evitar tratar factualidade, veracidade, conhecimento e alucinação como sinônimos perfeitos.

**Como usar:** construir um glossário operacional antes de escolher métricas.

### Language Models Hallucinate, but May Excel at Fact Verification — NAACL 2024

[Artigo](https://aclanthology.org/2024.naacl-long.62/)

Discute a diferença entre gerar uma afirmação factual e verificar uma afirmação apresentada. Essa distinção é central para separar o papel do gerador do papel do verificador.

**Como usar:** formular a comparação entre geração direta e verificação posterior sem assumir que a capacidade de verificar implica capacidade equivalente de gerar.

### Limitações de avaliação automática

A literatura também alerta que modelos usados como juízes podem apresentar vieses, por exemplo em função da ordem de apresentação das respostas. Portanto, uma avaliação feita por outro LLM não deve ser tratada como verdade independente.

**Como usar:** manter referências verificáveis e revisão humana para o piloto; se houver juiz automático depois, reportá-lo como uma fonte adicional de avaliação, não como ground truth.

## 7. Definições operacionais iniciais

| Termo | Uso nesta pesquisa |
|---|---|
| Ground truth | Resposta de referência sustentada por fonte verificável e registrada antes do teste |
| Evidência | Trecho ou fonte disponibilizada para avaliar uma afirmação |
| Afirmação atômica | Proposição que pode ser julgada individualmente |
| Supported | A evidência fornecida sustenta a afirmação |
| Unsupported | A evidência contradiz a afirmação ou não oferece suporte suficiente, conforme regra definida no protocolo |
| Undecidable | A evidência disponível não permite decidir se a afirmação é verdadeira ou falsa |
| Abstention | O modelo declara que não consegue responder com segurança |
| Over-abstention | Abstenção em casos nos quais a evidência é suficiente para responder |

A distinção entre UNSUPPORTED e UNDECIDABLE precisa ser fechada no protocolo: ausência de evidência não é necessariamente evidência de falsidade.

## 8. Critério para seguir adiante

R01 só deve virar implementação se:

1. as perguntas têm respostas de referência verificáveis;
2. as três estratégias podem ser comparadas sob condições equivalentes;
3. as métricas distinguem melhoria real de simples aumento de abstenções;
4. o custo e a latência podem ser medidos ou estimados sem ativar faturamento;
5. a usuária consegue explicar o protocolo e suas limitações.

## 9. Próxima ação

Ler a [metodologia proposta](R01-metodologia.md) e revisar especialmente a definição do dataset e das categorias de avaliação. Nenhum código ou chamada de API é necessário nesta etapa.
