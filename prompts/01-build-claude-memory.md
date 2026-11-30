# Step 01: Create CLAUDE.md

You are building Luperca Factory's Knowledge Hub. Read `sketch/plan.md` first; it is the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- `sketch/plan.md` (vision, architecture, stack, data sources, build sequence, rules).

## Task

Create `CLAUDE.md` at the repo root as the agent contract for this project, in English. Keep it tight and link to `sketch/plan.md` instead of repeating it. It must have exactly these 10 sections, in this order:

1. **Project Overview:** the mission from `sketch/plan.md` in one paragraph: a dark factory for premium sites, line C only, BR first; a Knowledge Hub that learns the owner's judgment; the critic as first consumer.
2. **Tech Stack (with versions):** Python 3.12, `uv`, LlamaIndex 0.12+, Pydantic 2.x, FastAPI 0.115+, PostgreSQL 16, MongoDB 7, Qdrant, Neo4j 5.x, SeaweedFS, OpenRouter (LLM), local HuggingFace multilingual embeddings, Docker Compose, MCP.
3. **Architecture Rules:**
   - The Ledger/Memory/Brain table (domain → store → engine).
   - One engine per domain, with the router picking the engine.
   - Qdrant and Neo4j are written only by the ingestion pipeline.
   - Sources are Postgres, Mongo and SeaweedFS.
   - API and MCP answers are Pydantic-validated.
   - The data hard rules: skip `_*` runs, tag `proof-fictional` and `test-2026-11-07` as synthetic, store the owner score as raw text plus a normalized 0–10 range and never drop it.
4. **Code Standards:** type hints everywhere, Pydantic models at every boundary, config only through `pydantic-settings` and env, ruff for lint and format, small modules, no silent `except`.
5. **Project Structure:** the tree `src/luperca_hub/{contracts,importer,ingestion,engines,router,api,mcp}`, `tests/`, `infra/`, `scripts/`, `docs/`, `prompts/`, `sketch/`, each with a one-line purpose.
6. **Naming Conventions:** snake_case modules and functions, PascalCase models, Postgres tables in plural snake_case, Mongo collections in snake_case, Neo4j labels in PascalCase and relationships in UPPER_SNAKE, env vars in UPPER_SNAKE with a domain prefix, prompt files `NN-<slug>.md`.
7. **Testing:**
   - `uv run pytest` runs offline tests.
   - `-m live` runs the tests that need the stores and `OPENROUTER_API_KEY`.
   - Every step ends with its gate.
   - Golden questions live in `tests/golden/`.
8. **Key References:** `sketch/plan.md` (source of truth), `docs/` (mapping, checks, eval results), and the LlamaIndex docs (link to the official docs site).
9. **Workflow:**
   - Build steps live in `prompts/`.
   - Read the next prompt (`NN-<slug>.md`) one at a time, run only that step, report its gate, and **wait for the owner's confirmation** before reading the next one.
   - Open decisions go to the owner with options and a recommendation.
   - No branches or commits unless the owner asks.
10. **Constraints:**
    - No LangChain.
    - No ChromaDB.
    - No in-memory vector stores outside tests.
    - No hardcoded model names (they come from config).
    - No frontend.
    - Repo content in English.
    - The old factory (`D:\Docs Brayam\Documentos\Luperca\factory\`) is read-only.

Commands that don't exist yet (`docker compose up`, `uv run ...`) are written as they will be, marked "(available from step NN)".

## Outputs

- `CLAUDE.md` at the repo root. Nothing else.

## Stop points

- None inside this step. If something in `sketch/plan.md` contradicts this prompt, stop and ask the owner instead of choosing.

## Gate

- All 10 section headings are present, in order.
- Every hard rule above appears.
- A fresh session asked "what are the three domains, which store backs each, and how do I proceed to the next step?" answers correctly from `CLAUDE.md` alone.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output or evidence. Then stop and wait for the owner's confirmation before reading the next prompt.
