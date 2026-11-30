# Step 07: Query engines (Ledger, Memory, Brain)

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- Postgres (the 7 Ledger tables and the read-only role from step 03).
- The Qdrant collection and Neo4j graph from step 06.
- `luperca_hub.config` and `luperca_hub.contracts`.
- `sketch/plan.md`: the example question for each domain.

## Task

Build `luperca_hub.engines` with one engine per domain, each behind a function `build_<domain>_engine(settings) -> QueryEngine`.

- **LLM setup:** verify the current LlamaIndex OpenRouter LLM package, propose the model(s) for text-to-SQL and synthesis with their cost per 1M tokens, and stop for the owner's choice. Put the model name in config, not in code.
- **Ledger:** `NLSQLTableQueryEngine` over the 7 tables, with table descriptions (`SQLTableSchema` context) explaining `score_min`/`score_max` and `synthetic`. The DB user is read-only.
- **Memory:** a `VectorStoreIndex` over the existing Qdrant collection, with a metadata filter that excludes `synthetic=true` by default.
- **Brain:** a `PropertyGraphIndex` from the existing Neo4j store, with a text-to-Cypher retriever restricted to the plan's schema. It is read-only.
- **CLI:** add `uv run luperca-ask --domain ledger|memory|brain "<q>"`.

The engines never write to Qdrant or Neo4j; only ingestion does.

## Outputs

- `src/luperca_hub/engines/` (one module per domain plus the LLM setup).
- The `luperca-ask` entry point in `pyproject.toml`.
- `docs/engine-checks.md`.

## Stop points

- **Model names (to be discussed in the plan):** after verifying the OpenRouter package, propose the model(s) with their cost per 1M tokens and a recommendation, and stop for the owner's choice before wiring the engines.
- **Paid LLM calls:** before any batch of paid LLM calls (OpenRouter), estimate the cost (number of calls, model, expected tokens, USD) and wait for the owner's OK.

## Gate

- Each domain answers its example question from `sketch/plan.md` correctly, checked by hand against the data.
- The three Q&As, with the checking query or evidence for each, are recorded in `docs/engine-checks.md`.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
