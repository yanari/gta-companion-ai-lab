# 0001. Tecnologia e organização inicial

- Status: aceito (item 4 substituído pelo [ADR 0004](0004-gemini-free-tier-como-primeiro-provedor.md))
- Data: 2026-12-08

## Contexto

O AI Lab começa do zero, como laboratório de aprendizado e portfólio público. Ele usa o GTA VI Companion como fonte de dados e baseline. A máquina disponível é um MacBook Air M2 com 8 GB de RAM. A pessoa dona do projeto vem de React/TypeScript/Flutter e está aprendendo Python.

## Decisões

| # | Decisão | Motivo |
|---|---|---|
| 1 | **Python 3.12** | O ecossistema de IA (PyTorch, transformers, MLX) costuma demorar a suportar versões novas. A 3.14 da máquina pode quebrar instalações nos experimentos E02/E03. |
| 2 | **uv** para versão do Python, ambiente virtual e dependências | Uma ferramenta só substitui pyenv + venv + pip, com lockfile (`uv.lock`) que garante builds reproduzíveis. É o equivalente mais próximo de `npm`/`pnpm`. |
| 3 | **pytest** para testes | Padrão de fato em Python, sintaxe simples (`assert`). |
| 4 | ~~**Anthropic API** como primeiro provedor~~ (substituído pelo ADR 0004: Gemini API, free tier), via SDK oficial | Uma API só reduz o que precisa ser aprendido de uma vez. A chamada fica isolada numa função por experimento, o que permite comparar outros provedores depois. |
| 5 | **Sem frameworks de abstração** (LangChain, LlamaIndex etc.) | O objetivo é entender o que acontece por baixo. Frameworks podem ser avaliados depois, num experimento próprio. |
| 6 | **Sem multi-provedor por enquanto** | Não existe ainda um experimento que compare provedores. |
| 7 | **Um diretório por experimento**, sem importações entre eles | Experimentos ficam legíveis isoladamente e podem ser abandonados sem efeito nos outros. |
| 8 | **`lab/` só nasce com a terceira repetição** de um código | Evita abstração prematura. |
| 9 | **Dados lidos via `GTA_COMPANION_DATA_DIR`**, sem cópia | O dataset já existe e é grande. As imagens são material da Rockstar e não podem ir para um repositório público. |
| 10 | **Repositório público** com código, docs, rótulos em texto e métricas agregadas; **sem** imagens do jogo, datasets proprietários nem credenciais | Portfólio visível sem violar direitos autorais. O `.gitignore` bloqueia imagens em todo o projeto. |
| 11 | **Documentação em pt-BR**, termos técnicos em inglês | Aprendizado na língua nativa, vocabulário igual ao da área. |
| 12 | **Sem treinamento ou fine-tuning** no início; modelos pesados via API, locais só pequenos | 8 GB de RAM. |

## Alternativas consideradas

- **pip + venv**: funciona, mas exige mais passos e não fixa a versão do Python nem gera lockfile por padrão.
- **Poetry**: mais lento e mais complexo que o uv para um projeto sem publicação de pacote.
- **Jupyter notebooks como formato principal**: bons para explorar, ruins para testar, revisar no git e reproduzir. Podem ser usados pontualmente, sem ser a base.
- **Copiar um subconjunto do dataset para cá**: mais simples de rodar, mas duplica dados e arrisca commitar imagens do jogo.

## Consequências

- Quem clonar o repositório não consegue rodar os experimentos com dados reais sem ter o dataset do GTA VI Companion. Os testes padrão precisam rodar sem esses dados.
- Os relatórios públicos mostram métricas e descrições, não prints do jogo.
- Rever o item 1 quando as bibliotecas usadas suportarem uma versão mais nova do Python.
- Rever o item 6 quando um experimento comparar provedores.
