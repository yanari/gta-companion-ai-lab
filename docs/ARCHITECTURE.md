# Arquitetura

> Atualizado em 2026-12-08. A arquitetura é deliberadamente mínima e cresce só quando um experimento precisar.

## Visão geral

```
gta-companion-ai-lab/
├── README.md               apresentação e setup
├── CLAUDE.md               instruções permanentes para o Claude Code
├── pyproject.toml          projeto Python (uv): versão, dependências, config do pytest
├── .python-version         fixa o Python 3.12 para o uv
├── .env.example            variáveis de ambiente necessárias (sem valores reais)
├── docs/
│   ├── VISION.md · ROADMAP.md · ARCHITECTURE.md · GLOSSARY.md
│   ├── decisions/          ADRs numerados
│   ├── experiments/        um documento por experimento + TEMPLATE.md
│   ├── units/              unidades de aprendizado, um documento por lição
│   └── exercises/          índice de exercícios + TEMPLATE.md; um documento por exercício iniciado
├── datasets/               rótulos e manifestos em texto; nunca imagens
├── experiments/            uma pasta por experimento, independente
├── exercises/              código dos desafios práticos, uma pasta por desafio
└── tests/                  testes do ambiente e, no futuro, de código compartilhado
```

## Experimentos são independentes

Cada experimento vive em `experiments/<id>_<nome>/`, por exemplo `experiments/e01_banner_vlm/`. Uma pasta contém:

- os scripts do experimento;
- os testes dele (`test_*.py`);
- `results/` com métricas agregadas (JSON ou Markdown).

Um experimento não importa código de outro. Se um código se repetir em três experimentos, ele vai para `lab/`, um pacote compartilhado que **ainda não existe** e será criado só nesse momento. Copiar e colar duas vezes é mais barato que errar a abstração.

## Integração com IA

- Usamos a Gemini API no free tier, com o SDK oficial `google-genai`, adicionado no E01-A ([ADR 0004](decisions/0004-gemini-free-tier-como-primeiro-provedor.md)).
- O free tier tem limite de pedidos por minuto: scripts que processam várias imagens esperam entre as chamadas.
- Cada experimento concentra a chamada ao modelo numa função pequena e explícita, por exemplo `ask_vlm(image, question) -> dict`. Assim dá para trocar de modelo ou provedor sem reescrever o resto.
- Não existe camada multi-provedor. Ela só será criada se um experimento comparar provedores de fato.

## Dados

```
GTA VI Companion (outro repositório, só leitura)        AI Lab (este repositório)
<GTA_COMPANION_DATA_DIR>/                               datasets/
├── observations/observations.jsonl  ──── lido ────▶    ├── <golden-set>.jsonl   (rótulos, commitados)
├── observations/images/*.png        ──── lido ────▶    └── README.md
└── ...                                                  experiments/*/results/   (métricas, commitadas)
```

- O caminho dos dados vem da variável `GTA_COMPANION_DATA_DIR`. O código nunca usa um caminho fixo.
- Imagens nunca são copiadas para cá. Os rótulos referenciam as imagens por caminho **relativo** a `GTA_COMPANION_DATA_DIR`.
- O `.gitignore` bloqueia imagens em todo o repositório, como proteção extra.
- O projeto antigo nunca é modificado: nenhum script grava arquivos dentro de `GTA_COMPANION_DATA_DIR`.

## Configuração e segredos

- `.env` (fora do git) guarda `GEMINI_API_KEY` e `GTA_COMPANION_DATA_DIR`.
- `.env.example` (no git) documenta as variáveis sem valores reais.

## Testes

- `uv run pytest` roda os testes de `tests/`, `experiments/` e `exercises/`.
- Testes que chamam a API real ou leem os dados de gameplay serão marcados para rodar à parte. Assim o conjunto padrão continua rápido, gratuito e roda sem os dados. A forma de marcar será decidida no E01-A.

## Fora da arquitetura por enquanto

Banco vetorial, servidor HTTP, UI, Docker, CI e notebooks. Cada um entra só quando um experimento mostrar a necessidade, com um ADR.
