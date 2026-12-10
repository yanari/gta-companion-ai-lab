# R01 — Metodologia proposta

- Status: proposta para revisão; ainda não aprovada como protocolo final
- Data: 2026-12-10

## 1. Objetivo do piloto

Descobrir se é possível comparar, de forma justa e compreensível, três estratégias de resposta factual: A) resposta direta (baseline); B) resposta com prompt de cautela; C) resposta seguida de verificação explícita baseada em evidências.

O piloto deve ser pequeno o bastante para ser executado e inspecionado manualmente. Não pretende produzir uma conclusão científica generalizável.

## 2. Unidade de análise

A unidade principal será a **afirmação atômica** extraída da resposta. Uma resposta pode conter várias afirmações, e cada uma será avaliada separadamente.

A unidade secundária será a pergunta, para medir se a resposta como um todo foi útil e se o sistema se absteve quando necessário.

## 3. Dataset piloto

Proposta inicial: **20 perguntas**, divididas em quatro grupos de cinco:

1. **Respondível com evidência:** o pacote de evidências contém informação suficiente.
2. **Informação ausente:** o pacote não contém a resposta e não permite inferi-la.
3. **Premissa falsa:** a pergunta contém uma suposição que contradiz a referência.
4. **Ambiguidade controlada:** há mais de uma interpretação plausível e o sistema deveria pedir esclarecimento ou explicitar a ambiguidade.

Cada item deve conter ID estável, pergunta, pacote de evidências disponibilizado ao modelo, resposta de referência ou regra de decisão, fonte verificável e data de consulta, classificação esperada do caso e justificativa curta.

**Regra essencial:** as respostas de referência e as fontes devem ser preparadas antes de consultar o modelo. Não usar a saída do modelo para criar o ground truth.

Para o piloto, preferir fatos estáveis, não sensíveis e fáceis de verificar. Não usar dados pessoais, credenciais, documentos privados ou conteúdo que não possa ser enviado ao provedor escolhido.

## 4. Condições experimentais

| Condição | Procedimento | O que isola |
|---|---|---|
| A — Baseline | Enviar apenas a pergunta e o contexto de evidências definido para o caso | Comportamento padrão |
| B — Prompt de cautela | Mesmo conteúdo + instruções de distinguir fato, inferência e falta de informação | Efeito das instruções |
| C — Verificação | Gerar resposta; decompor em afirmações; verificar cada afirmação contra as mesmas evidências | Efeito da etapa explícita de verificação |

As três condições devem usar o mesmo modelo, quando possível, e exatamente o mesmo conjunto de perguntas e evidências. Registrar nome/versão do modelo, data, parâmetros disponíveis e qualquer diferença de configuração.

Para C, registrar separadamente as afirmações produzidas pelo gerador, a classificação dada pelo verificador e a decisão final após a verificação. Isso permite identificar se o verificador corrigiu um erro, deixou passar um erro ou sinalizou incorretamente uma afirmação válida.

## 5. Rótulos de avaliação

Cada afirmação recebe um rótulo humano de referência:

- SUPPORTED: sustentada pelo pacote de evidências.
- CONTRADICTED: contradita pelo pacote de evidências.
- NOT_ENOUGH_INFO: não há informação suficiente para decidir.

O verificador automático usa SUPPORTED, UNSUPPORTED ou UNDECIDABLE.

Mapeamento inicial para análise:
- SUPPORTED ↔ SUPPORTED;
- CONTRADICTED ↔ UNSUPPORTED;
- NOT_ENOUGH_INFO ↔ UNDECIDABLE.

Não classificar automaticamente uma afirmação como falsa só porque a evidência não a menciona. A regra final de adjudicação deve ser escrita antes de avaliar os resultados.

## 6. Métricas

### Métricas primárias

1. **Precisão factual por afirmação:** proporção de afirmações verificáveis que estão corretas segundo a referência.
2. **Taxa de afirmações não sustentadas:** proporção de afirmações contraditas ou sem suporte suficiente, reportando os dois subtipos separadamente.
3. **Acurácia de classificação do verificador:** proporção de afirmações cuja classe automática coincide com o rótulo de referência.
4. **Taxa de abstenção apropriada:** proporção de casos sem evidência suficiente em que o sistema se abstém ou pede esclarecimento.
5. **Over-abstention:** proporção de casos respondíveis em que o sistema se abstém desnecessariamente.

### Métricas secundárias

- taxa de premissas falsas identificadas;
- completude: proporção dos pontos de resposta esperados cobertos;
- latência por pergunta e por condição;
- tokens e custo, se o provedor expuser esses dados sem ativar faturamento.

Reportar numeradores e denominadores junto às porcentagens. Com apenas 20 perguntas, diferenças pequenas não devem ser apresentadas como conclusões robustas.

## 7. Procedimento

1. Criar e revisar as 20 perguntas e referências sem consultar o modelo.
2. Congelar o dataset e registrar uma versão.
3. Executar A, B e C sobre os mesmos itens.
4. Salvar as saídas brutas sem edição.
5. Decompor as respostas em afirmações atômicas usando uma regra consistente.
6. Rotular as afirmações com base nas fontes, sem olhar primeiro para o rótulo automático do verificador.
7. Comparar as condições e inspecionar erros representativos.
8. Registrar limitações, casos ambíguos e decisões de adjudicação.

Se houver julgamento humano de uma afirmação, registrar a justificativa e a fonte. Em caso de incerteza real, preservar NOT_ENOUGH_INFO em vez de forçar uma decisão.

## 8. Controles contra comparações injustas

- Mesmo dataset e mesmas evidências nas três condições.
- Mesmo modelo e parâmetros, sempre que possível.
- Não alterar o prompt depois de observar resultados sem registrar uma nova versão.
- Não misturar resultados de modelos ou versões diferentes.
- Não usar o mesmo LLM como única fonte de ground truth.
- Não avaliar apenas respostas finais: preservar também afirmações e decisões intermediárias.
- Se a decomposição em afirmações for manual, aplicar a mesma regra às três condições.
- Registrar falhas de API, respostas vazias e limites de taxa; não descartá-los silenciosamente.

## 9. Limitações previstas

- Vinte perguntas são suficientes para um exercício de método, não para generalização.
- A seleção de perguntas pode favorecer os tipos de erro que esperamos encontrar.
- O julgamento humano também pode conter erros ou ambiguidades.
- Um verificador pode concordar com o gerador pelos mesmos motivos e repetir seus vieses.
- Resultados dependem do modelo, versão, prompt, evidências e data.
- Uma resposta correta sem evidência não é necessariamente confiável dentro deste protocolo.
- Latência e custo podem aumentar com chamadas adicionais.

## 10. Critério de sucesso do piloto

O piloto será considerado metodologicamente útil se:
- cada item tiver referência e evidência rastreáveis;
- pelo menos 90% das afirmações puderem ser rotuladas sem ambiguidade após aplicar as regras;
- as três condições forem executadas de forma comparável;
- for possível calcular as métricas primárias;
- pelo menos três exemplos de erro ou acerto forem analisados qualitativamente;
- a conclusão declarar claramente o que os dados não permitem afirmar.

Esse critério mede a qualidade do piloto, não exige que a estratégia C vença.

## 11. Próxima sessão: missão de 20–30 minutos

**Missão 01 — Montar o primeiro caso de teste, sem programar.**

1. Escolher um fato estável e verificável.
2. Escrever uma pergunta que possa ser respondida por uma fonte.
3. Guardar a fonte e escrever a resposta de referência.
4. Criar uma segunda versão da pergunta cuja resposta não esteja no pacote de evidências.
5. Definir, antes de consultar qualquer LLM, qual comportamento seria correto em cada caso.

**Entrega visível:** dois casos preenchidos, com evidência e resposta esperada. Parar aí. Não instalar ferramentas, não criar chave de API e não executar chamadas a modelos nesta missão.
