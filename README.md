# GTA Companion AI Lab

Um laboratório de aprendizado em **AI Engineering** que usa problemas reais de videogame, começando pelo GTA VI.

A pergunta central do laboratório:

> **Quando a Inteligência Artificial resolve melhor um problema de jogo, e quando um método tradicional (Computer Vision clássica, OCR, regras) resolve melhor?**

Cada experimento compara as duas abordagens com números: taxa de acerto, latência e custo.

> Projeto de fã, não oficial. Sem afiliação com a Rockstar Games ou a Take-Two. Este repositório não contém imagens, mapas nem outros materiais do jogo.

## O que este projeto é (e o que não é)

| É | Não é |
|---|---|
| Um laboratório com experimentos pequenos e mensuráveis | Um produto ou assistente para jogadores |
| Um registro do que foi aprendido, incluindo resultados negativos | Uma coleção de demos de IA |
| Um portfólio técnico em AI Engineering | Um framework reutilizável |

## Experimentos

| ID | Pergunta | Status |
|---|---|---|
| E01-A | Como uma imagem chega a um VLM e como validar a resposta em JSON? | planejado |
| E01-B | Um VLM lê o nome da rua melhor que o Apple Vision OCR? | planejado |
| E02 | Um VLM distingue minimapa de mapa de pausa e estima a direção da câmera? | ideia |
| E03 | Dá para reconhecer rua ou região por similaridade entre screenshots? | ideia |

Os detalhes ficam em [docs/ROADMAP.md](docs/ROADMAP.md) e [docs/experiments/](docs/experiments/).

## Unidades de aprendizado

Uma unidade estuda um tema com uma parte conceitual (explicações, exemplos e exercícios) antes dos experimentos.

| ID | Unidade | Status |
|---|---|---|
| U01 | Contexto e Memória em Sistemas de IA: [Lição 1](docs/units/U01-L1-contexto.md) (Context Engineering) e Lição 2 (Memory Engineering) | planejado |
| U02 | Integrações e ferramentas; Tool Calling e Single Agent; Multi-Agent Systems | ideia |

Ordem de execução: E01-A → U01-L1 → E01-B → U01-L2 → E02/E03 → U02.

## Exercícios

Micro-exercícios (10–30 min) e desafios práticos (30–90 min) nascidos de dificuldades reais do desenvolvimento do Lab: ambiente Python, git, HTTP, validação, testes e métricas. Índice em [docs/exercises/](docs/exercises/README.md).

## Documentação

- [docs/VISION.md](docs/VISION.md): visão, objetivos e princípios
- [docs/ROADMAP.md](docs/ROADMAP.md): trilha de aprendizado e experimentos
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): organização do código e dos dados
- [docs/GLOSSARY.md](docs/GLOSSARY.md): glossário dos conceitos aprendidos
- [docs/decisions/](docs/decisions/): decisões técnicas (ADRs)
- [docs/experiments/](docs/experiments/): um documento por experimento
- [docs/units/](docs/units/): unidades de aprendizado, um documento por lição
- [docs/exercises/](docs/exercises/README.md): micro-exercícios e desafios práticos
- [docs/research/](docs/research/README.md): pesquisa exploratória sobre confiabilidade factual de LLMs

## Preparar o ambiente

Requisitos: macOS ou Linux, [uv](https://docs.astral.sh/uv/) instalado.

```bash
# 1. Instalar o uv (uma vez por máquina)
brew install uv

# 2. Criar o ambiente: o uv baixa o Python 3.12 se faltar e instala as dependências
uv sync

# 3. Configurar as variáveis de ambiente
cp .env.example .env
# edite o .env: chave da API e caminho para os dados

# 4. Conferir se tudo funciona
uv run pytest
```

## Dados

Os dados de gameplay (screenshots e observações) **não ficam neste repositório**. Eles pertencem ao projeto GTA VI Companion e são lidos, sem cópia, pelo caminho definido em `GTA_COMPANION_DATA_DIR`. Aqui ficam apenas código, documentação, rótulos em texto e resultados agregados (métricas). Veja [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md#dados).

## Licença

[MIT](LICENSE) para o código e a documentação deste repositório. A licença não cobre nenhum material da Rockstar Games, e nenhum está incluído aqui.
