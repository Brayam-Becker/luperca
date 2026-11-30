# CLAUDE.md — Luperca Factory Knowledge Hub

Agent contract for this repo. The source of truth is [`sketch/plan.md`](sketch/plan.md); this file does not repeat it. If the two disagree, stop and ask the owner.

## 1. Project Overview

Luperca Factory is a dark factory for premium websites: a client brief goes in and a production-ready site comes out, built by agents with minimal human touch. This version covers **line C (site) only**, for the **Brazil (BR)** market first (US later). The old factory ran end to end but never learned from the owner's judgment (critic 56/60 where the owner gave 1/10). This repo builds the **Knowledge Hub**: a RAG layer that turns every run, score, owner rejection and lesson into queryable knowledge, so the factory learns the owner's taste. Its **first consumer is the critic**, which asks the hub what the owner already approved or rejected before it scores a site. See [`sketch/plan.md`](sketch/plan.md) § Vision.

## 2. Tech Stack (with versions)

| Component | Technology | Version |
|-----------|------------|---------|
| Language | Python | 3.12 |
| Package / env manager | `uv` | latest |
| RAG framework | LlamaIndex | 0.12+ |
| Contracts | Pydantic | 2.x |
| API | FastAPI | 0.115+ |
| Ledger store | PostgreSQL | 16 |
| Source: events and feedback | MongoDB | 7 |
| Memory store (vectors) | Qdrant | latest |
| Brain store (graph) | Neo4j | 5.x |
| Object storage (data lake) | SeaweedFS | latest |
| LLM | OpenRouter (paid) | model from config |
| Embeddings | Local HuggingFace model, multilingual (PT + EN) | model from config |
| Local environment | Docker Compose | — |
| Agent protocol | MCP (Model Context Protocol) | — |

Exact model names, chunking and ports are "to be discussed" in the plan; never pick them silently.

## 3. Architecture Rules

The hub has three cognitive domains. Each maps to one store and one LlamaIndex engine:

| Domain | Holds | Store | Engine |
|--------|-------|-------|--------|
| **Ledger** | Facts and numbers: jobs, owner vs critic scores, cost, QA | PostgreSQL | `NLSQLTableQueryEngine` |
| **Memory** | Documents and history: briefs, concepts, owner comments, postmortems, rules | Qdrant | `VectorStoreIndex` |
| **Brain** | Relationships: client → job → section → reference → decision → score | Neo4j | `PropertyGraphIndex` |

- **One engine per domain.** The router (`SubQuestionQueryEngine`) splits a question, picks the engine for each sub-question, and merges the answers.
- **Derived, not raw.** Qdrant and Neo4j are written **only by the ingestion pipeline**, never by hand, by the importer or by the factory line.
- **Sources are PostgreSQL, MongoDB and SeaweedFS.** Ingestion reads from them; nothing else is a source.
- **Validated answers.** Every API and MCP answer is a Pydantic model, validated before it leaves the hub.

**Data hard rules** (importer and ingestion):
- **Skip `_*` runs.** Folders in the old `runs/` starting with `_` are test/adversarial runs and are never imported.
- **Tag synthetic runs.** `proof-fictional` and `test-2026-11-07` are tagged `synthetic` and never treated as real owner taste.
- **Never drop the owner score.** Store it as raw text (`score_raw`) **and** as a normalized 0–10 range (`score_min`, `score_max`). The old `metrics.mjs` dropped non-numeric scores and lost the most valuable signal.

## 4. Code Standards

- Type hints on every function, method and module-level value.
- Pydantic models at every boundary: importer input, store rows/documents, engine output, API, MCP.
- Config only through `pydantic-settings` reading env vars (and `.env`). No literals for URLs, credentials, ports or model names in code.
- `ruff` for lint and format (`uv run ruff check .`, `uv run ruff format .`, available from step 02).
- Small, single-purpose modules.
- No silent `except`: catch specific exceptions, then log, re-raise or return a typed error. Never `except: pass`.

## 5. Project Structure

```
src/luperca_hub/
  contracts/   Pydantic models: domain records and API/MCP contracts
  importer/    Backfill from the old factory's runs/ into Postgres, Mongo, SeaweedFS
  ingestion/   LlamaIndex readers and indexing from the sources into Qdrant and Neo4j
  engines/     One query engine per domain: Ledger, Memory, Brain
  router/      SubQuestion routing across engines and answer merging
  api/         FastAPI serving layer (/query, /docs)
  mcp/         MCP server exposing the hub as a tool for the critic
tests/         Offline and live tests; golden questions in tests/golden/
infra/         Docker Compose and store init scripts
scripts/       One-off and operator scripts (backfill, reindex, checks)
docs/          Data mapping, checks and eval results
prompts/       Build steps, one per file (NN-<slug>.md)
sketch/        Project plan (plan.md, source of truth)
```

The layout is created in step 02; until then only `prompts/` and `sketch/` exist.

## 6. Naming Conventions

| Thing | Convention | Example |
|-------|------------|---------|
| Python modules, functions, variables | `snake_case` | `owner_scores.py`, `normalize_score()` |
| Pydantic models and classes | `PascalCase` | `OwnerScore`, `HubAnswer` |
| Postgres tables | plural `snake_case` | `critic_scores`, `owner_scores` |
| Mongo collections | `snake_case` | `owner_feedback`, `critic_verdicts` |
| Neo4j labels | `PascalCase` | `Job`, `Reference`, `Verdict` |
| Neo4j relationships | `UPPER_SNAKE` | `USED_REFERENCE`, `HAS_ROUND` |
| Env vars | `UPPER_SNAKE` with a domain prefix | `POSTGRES_HOST`, `QDRANT_URL`, `OPENROUTER_API_KEY`, `HUB_LLM_MODEL` |
| Prompt files | `NN-<slug>.md` | `01-build-claude-memory.md` |

## 7. Testing

- `uv run pytest` runs the **offline** tests: no stores, no network, no API key (available from step 02).
- `uv run pytest -m live` runs the tests that need the running stores (`docker compose up`) and `OPENROUTER_API_KEY` (available from step 03).
- In-memory or fake stores are allowed only inside tests.
- Golden questions live in `tests/golden/` (available from step 11; the set and target critic–owner agreement are "to be discussed" in the plan).
- **Every step ends with its gate**: run it and report each item as passed or failed, with command output.

## 8. Key References

- [`sketch/plan.md`](sketch/plan.md): the source of truth (vision, architecture, stack, data sources, build sequence, design decisions).
- [`docs/`](docs/): data mapping, checks and eval results (created from step 02 on).
- LlamaIndex official docs: <https://docs.llamaindex.ai/>

## 9. Workflow

- Build steps live in [`prompts/`](prompts/), one per file, named `NN-<slug>.md` (`01` … `12`).
- To proceed: read **only the next** prompt, run only that step, run and report its gate, then **stop and wait for the owner's confirmation** before reading the following prompt. Never read ahead or start a later step's work.
- Open decisions (anything "to be discussed" in the plan, or a contradiction between a prompt and the plan) go to the owner with options and a recommendation. Do not choose silently.
- No branches or commits unless the owner asks.

## 10. Constraints

- No LangChain.
- No ChromaDB.
- No in-memory vector stores outside tests.
- No hardcoded model names; they come from config (env via `pydantic-settings`).
- No frontend.
- All repo content in English.
- The old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` is **read-only**: read it, never write, move or delete anything there.
