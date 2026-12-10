# MX-01: `pyproject.toml`, `uv.lock` and `.venv`: who does what

- Category: micro-exercise
- Status: in progress
- Difficulty: easy
- Estimated time: 20 min
- When: prerequisite for E01-A
- Relationship with the roadmap: prepares E01-A, which will add the first runtime dependency (the `google-genai` SDK) with `uv add`
- Origin: experience
- Dates: start 2026-12-08 · end —

> This document is self-contained: it can be used with another tool (for example, a tutor) without needing other Lab files.

## 1. Problem that motivated the exercise

During the Lab setup, the project wouldn't run because `uv` wasn't installed. After `brew install uv`, a single `uv sync` downloaded a new Python, created a `.venv/` folder, installed five packages (only one had been asked for) and generated a `uv.lock` file. Everything worked, but it wasn't clear **which file does what** and what happens if one of them disappears.

In the JavaScript world, the equivalent is already familiar: `package.json`, `package-lock.json` and `node_modules/`. This exercise uses that familiarity as a bridge.

## 2. Learning goal

When I finish, I can:

- explain the role of `pyproject.toml`, `uv.lock` and `.venv/` in my own words;
- say which of them goes into git and which doesn't, and why;
- explain the difference between **declaring** and **locking** a dependency. This applies to any package manager (npm, pnpm, Flutter's pub, Cargo).

## 3. Concepts needed

**Dependency:** a third-party library the project uses. Example: the Lab uses `pytest` to run tests.

**Transitive dependency:** a dependency of your dependency. You ask for A; A needs B and C; all three end up installed.

**Version range / constraint:** a rule that accepts several versions, instead of one exact version. Example in npm: `"react": "^18.2.0"` accepts 18.2.0, 18.3.1, …, but not 19.0.0. In Python, `>=8` accepts any version 8 or higher.

**Virtual environment:** a folder with a Python and the libraries of **a single project**, isolated from the system Python and from other projects. It resembles `node_modules/`, with one difference: the virtual environment also holds the Python interpreter itself.

**Reproducibility:** running the project on another machine, or six months from now, and getting exactly the same set of libraries.

## 4. Question to answer before starting

> If `uv.lock` didn't exist, what could turn out differently on someone else's machine?

## 5. My answer

*(Fill in before doing the task. Getting it wrong is part of it: the prediction is what makes the test useful.)*



## 6. Proposed task

Run everything at the project root (`gta-companion-ai-lab/`).

**Part A: observe (5 min)**

1. Open `pyproject.toml`. Find where `pytest` appears and note **how** the version is written.
2. Run `grep -A2 'name = "pytest"' uv.lock` and note how the `pytest` version appears there.
3. Run `ls .venv/bin | head` and `.venv/bin/python --version`.
4. Run `git ls-files | grep -E 'pyproject|uv.lock|.venv'` to see which of these files git tracks. Then check the `.gitignore`.
5. Build a table with three columns (Python file, npm equivalent, goes into git?).

**Part B: predict and test (10 min)**

6. **Before running**, write here what you expect these commands to do:
   ```bash
   rm -rf .venv
   uv sync
   uv run pytest
   ```
   Questions to guide the prediction: does the folder come back? Will the installed versions be the same as before? Does uv need to download Python again? Does the test pass?

   *My prediction:*

7. Run the commands and compare with your prediction. Note what matched and what surprised you.

   > `.venv/` can be recreated at any time with `uv sync`, so deleting it loses nothing. `rm -rf` on any other path is dangerous: check the command before pressing Enter.

**Part C: explain (5 min)**

8. ADR 0001 ruled out `pip` + `venv` and Poetry. With what you saw here, explain in your own words **one** thing uv did in this exercise that `pip` + `venv` wouldn't do on their own.

## 7. Completion criterion

- The answer in section 5 and the prediction in step 6 were written **before** running the commands.
- The table in step 5 is filled in.
- The difference between **declaring** (`pyproject.toml`) and **locking** (`uv.lock`) a dependency is explained in one sentence of your own.

## 8. Understanding check

- **Explain:** without looking at this document, what does each of the three items hold?
- **Predict:** someone edits `pyproject.toml` by hand, changes `pytest>=8` to `pytest>=10` and runs nothing. Do `uv.lock` and `.venv/` change on their own? What happens on the next `uv run pytest`?
- **Modify:** not applicable. There is no code; this exercise's modification is the Part B experiment.
- **Defend:** why does `uv.lock` go into git and `.venv/` doesn't, if both describe the same libraries?

## 9. Findings

*(Fill in when finished.)*
