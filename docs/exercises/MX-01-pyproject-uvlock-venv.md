# MX-01: `pyproject.toml`, `uv.lock` e `.venv`: quem é quem

- Categoria: micro-exercício
- Status: em andamento
- Dificuldade: fácil
- Tempo estimado: 20 min
- Quando: pré-requisito do E01-A
- Relação com o roadmap: prepara o E01-A, que vai adicionar a primeira dependência de runtime (o SDK `google-genai`) com `uv add`
- Origem: experiência
- Datas: início 2026-12-08 · fim —

> Este documento é autocontido: dá para usá-lo com outra ferramenta (por exemplo, uma tutora) sem precisar de outros arquivos do Lab.

## 1. Problema que motivou o exercício

No setup do Lab, o projeto não rodava porque o `uv` não estava instalado. Depois de `brew install uv`, um único `uv sync` baixou um Python novo, criou uma pasta `.venv/`, instalou cinco pacotes (só um tinha sido pedido) e gerou um arquivo `uv.lock`. Tudo funcionou, mas sem ficar claro **qual arquivo faz o quê** e o que acontece se um deles sumir.

No mundo JavaScript, o equivalente já é familiar: `package.json`, `package-lock.json` e `node_modules/`. Este exercício usa essa familiaridade como ponte.

## 2. Objetivo de aprendizagem

Ao terminar, consigo:

- explicar o papel de `pyproject.toml`, `uv.lock` e `.venv/` com minhas palavras;
- dizer qual deles vai para o git e qual não vai, e por quê;
- explicar a diferença entre **declarar** e **travar** uma dependência. Isso vale para qualquer gerenciador de pacotes (npm, pnpm, pub do Flutter, Cargo).

## 3. Conceitos necessários

**Dependência (dependency):** uma biblioteca de terceiros que o projeto usa. Exemplo: o Lab usa o `pytest` para rodar testes.

**Dependência transitiva (transitive dependency):** uma dependência da sua dependência. Você pede A; A precisa de B e C; os três acabam instalados.

**Intervalo de versões (version range / constraint):** uma regra que aceita várias versões, em vez de uma versão exata. Exemplo no npm: `"react": "^18.2.0"` aceita 18.2.0, 18.3.1, …, mas não 19.0.0. Em Python, `>=8` aceita qualquer versão 8 ou maior.

**Ambiente virtual (virtual environment):** uma pasta com um Python e as bibliotecas de **um projeto só**, isolada do Python do sistema e dos outros projetos. Lembra o `node_modules/`, com uma diferença: o ambiente virtual também guarda o próprio interpretador Python.

**Reprodutibilidade (reproducibility):** rodar o projeto em outra máquina, ou daqui a seis meses, e obter exatamente o mesmo conjunto de bibliotecas.

## 4. Pergunta para responder antes de começar

> Se o `uv.lock` não existisse, o que poderia dar diferente na máquina de outra pessoa?

## 5. Minha resposta

*(Preencher antes de fazer a tarefa. Errar aqui faz parte: a previsão é o que torna o teste útil.)*



## 6. Tarefa proposta

Rode tudo na raiz do projeto (`gta-companion-ai-lab/`).

**Parte A: observar (5 min)**

1. Abra o `pyproject.toml`. Ache onde o `pytest` aparece e anote **como** a versão está escrita.
2. Rode `grep -A2 'name = "pytest"' uv.lock` e anote como a versão do `pytest` aparece ali.
3. Rode `ls .venv/bin | head` e `.venv/bin/python --version`.
4. Rode `git ls-files | grep -E 'pyproject|uv.lock|.venv'` para ver quais desses arquivos o git acompanha. Depois confira no `.gitignore`.
5. Monte uma tabela com três colunas (arquivo do Python, equivalente no npm, vai para o git?).

**Parte B: prever e testar (10 min)**

6. **Antes de rodar**, escreva aqui o que você espera que aconteça com estes comandos:
   ```bash
   rm -rf .venv
   uv sync
   uv run pytest
   ```
   Perguntas para guiar a previsão: a pasta volta? As versões instaladas serão as mesmas de antes? O uv precisa baixar o Python de novo? O teste passa?

   *Minha previsão:*

7. Rode os comandos e compare com a sua previsão. Anote o que bateu e o que surpreendeu.

   > A `.venv/` se recria a qualquer momento com `uv sync`, então apagá-la não perde nada. Já `rm -rf` em qualquer outro caminho é perigoso: confira o comando antes de apertar Enter.

**Parte C: explicar (5 min)**

8. O ADR 0001 descartou `pip` + `venv` e Poetry. Com o que você viu aqui, explique com suas palavras **uma** coisa que o uv fez neste exercício e que o `pip` + `venv` não faria sozinho.

## 7. Critério de conclusão

- A resposta da seção 5 e a previsão do passo 6 foram escritas **antes** de rodar os comandos.
- A tabela do passo 5 está preenchida.
- A diferença entre **declarar** (`pyproject.toml`) e **travar** (`uv.lock`) uma dependência está explicada numa frase sua.

## 8. Verificação de compreensão

- **Explicar:** sem consultar este documento, o que cada um dos três itens guarda?
- **Prever:** alguém edita o `pyproject.toml` à mão, muda `pytest>=8` para `pytest>=10` e não roda nada. O `uv.lock` e a `.venv/` mudam sozinhos? O que acontece no próximo `uv run pytest`?
- **Modificar:** não se aplica. Não há código; a modificação deste exercício é o experimento da Parte B.
- **Defender:** por que o `uv.lock` vai para o git e a `.venv/` não, se os dois descrevem as mesmas bibliotecas?

## 9. Aprendizados

*(Preencher ao terminar.)*
