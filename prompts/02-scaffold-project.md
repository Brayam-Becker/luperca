# Step 02: Scaffold the project

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- `CLAUDE.md` (project structure, code standards, naming conventions).
- `sketch/plan.md` (stack and stores).

## Task

Scaffold the project with `uv`:

- `pyproject.toml` with Python 3.12, plus ruff and pytest config (register a `live` marker; offline tests run by default).
- `src/luperca_hub/` with empty subpackages `contracts`, `importer`, `ingestion`, `engines`, `router`, `api` and `mcp`, each with a one-line docstring.
- `tests/`, `infra/` and a `.env.example`.
- `.gitignore` covering `.env`, `.venv` and data volumes.

Add `src/luperca_hub/config.py` that uses `pydantic-settings` to load every connection string and key from env (Postgres, Mongo, Qdrant, Neo4j, SeaweedFS, OpenRouter). Every setting in `config.py` has a matching entry in `.env.example`, with placeholder values only.

Do not add LlamaIndex dependencies yet.

## Outputs

- `pyproject.toml`, `uv.lock`, `.gitignore`, `.env.example`.
- `src/luperca_hub/__init__.py`, `src/luperca_hub/config.py` and the 7 subpackages.
- `tests/` and `infra/` directories.

## Stop points

- None inside this step. Do not choose ports here; step 03 decides them. Use the stores' default ports as placeholders in `.env.example`.

## Gate

- `uv sync` succeeds.
- `uv run ruff check` is clean.
- `uv run pytest` runs (0 tests is fine).
- `uv run python -c "import luperca_hub"` works.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
