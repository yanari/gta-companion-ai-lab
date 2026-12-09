# 0004. Gemini API (free tier) como primeiro provedor

- Status: aceito
- Data: 2026-12-08
- Substitui: item 4 do [ADR 0001](0001-tecnologia-e-organizacao.md) (Anthropic API como primeiro provedor)

## Contexto

O ADR 0001 escolheu a Anthropic API como primeiro provedor. Durante o setup, o login pelo `ant` CLI funcionou, mas a primeira chamada real voltou com `400 invalid_request_error`: "Your credit balance is too low". A organização do Console não tem créditos, e usar a Anthropic exigiria comprar créditos.

O Lab é feito sem renda no momento, então **custo é uma restrição real**, não uma preferência. Ao mesmo tempo, a dona do projeto assina o Google AI Pro.

Opções de custo levantadas em 2026-12-08:

| Opção | Custo para começar |
|---|---|
| Anthropic API | compra de créditos (alguns dólares) |
| Gemini API, créditos mensais do Google AI Pro | pré-pagamento mínimo de $5 no faturamento do Google Cloud para poder usar os créditos |
| **Gemini API, free tier** | **$0**: sem cartão e sem faturamento, com limites de uso |

## Decisão

1. **A Gemini API, no free tier, é o primeiro provedor do Lab**, começando pelo E01-A.
2. Usar o **SDK oficial do Google** (`google-genai`), sem frameworks de abstração. Continua valendo o item 5 do ADR 0001.
3. Autenticação por **chave do Google AI Studio** em `GEMINI_API_KEY`, no `.env`.
4. Começar pelos modelos **Flash / Flash-Lite**, que estão no free tier e aceitam imagem. O modelo exato é escolhido na sessão do E01-A, depois de conferir os limites no AI Studio.
5. A chamada ao modelo continua isolada numa função pequena por experimento. Isso mantém a porta aberta para comparar provedores.
6. **Nenhuma cobrança sem decisão explícita.** O faturamento do Google Cloud (e com ele os créditos do AI Pro) só é ativado se o free tier não bastar para um experimento, e isso será registrado num ADR.
7. **Só enviar ao free tier dados que podem ser vistos pelo Google.** No free tier, o Google pode usar o conteúdo enviado para melhorar os produtos. Screenshots do jogo podem; dados pessoais, credenciais ou arquivos privados não.

## Alternativas consideradas

- **Comprar créditos da Anthropic:** mantém o plano original e a documentação, mas custa dinheiro desde o primeiro dia.
- **Usar os créditos mensais do Google AI Pro:** exige o pré-pagamento de $5. Fica como reserva, caso os limites do free tier fiquem pequenos.
- **Um modelo local pequeno (via MLX):** custo zero e sem limite de pedidos, mas exige aprender inferência local antes da primeira chamada de API. Isso contraria a ordem da trilha: inferência local é tema do E02.

## Consequências

- **O aprendizado não muda.** VLM, entrada multimodal, structured output e validação existem nos dois provedores. Os nomes da API mudam: na Gemini, o histórico vai em `contents`, os papéis são `user` e `model` e as instruções gerais ficam em `system_instruction`. Na Anthropic, os equivalentes são `messages`, `user`/`assistant` e `system`.
- **Limites de uso:** os relatos de 2026 falam em cerca de 5 pedidos por minuto no free tier, e o Google não publica mais a tabela; o valor real aparece no AI Studio. Os scripts precisam respeitar esse limite, por exemplo esperando entre as chamadas. O E01-B (~50 imagens) cabe nesse limite.
- **Variação dos limites:** os modelos e limites do free tier mudam com frequência. Os resultados documentados devem registrar o modelo e a data.
- **Anthropic fica para depois:** o login do `ant` CLI continua configurado. Um experimento futuro pode comparar provedores, e aí sim com créditos comprados de propósito.
- **Rever quando:** o free tier não bastar para um experimento, ou houver orçamento para comparar provedores.
