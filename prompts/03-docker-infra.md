# Step 03: Docker Compose + init scripts

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- `sketch/plan.md`: the Data Sources section (the 7 Ledger tables, the 4 Mongo collections, the SeaweedFS paths, the Neo4j Cypher block).
- `src/luperca_hub/config.py` and `.env.example` from step 02.

## Task

Write `docker-compose.yml` for PostgreSQL 16, MongoDB 7, Qdrant, Neo4j 5 and SeaweedFS. Each service gets a healthcheck, a named volume and credentials from `.env`.

- **Ports:** propose a port map (default ports vs. offset ports to avoid clashes on the owner's PC) and stop for approval.
- **Postgres:** `infra/postgres/init.sql` creates the 7 Ledger tables from the plan (`clients`, `jobs`, `rounds`, `critic_scores`, `owner_scores`, `costs`, `qa_results`), with FKs and a `synthetic boolean` on `jobs`. `owner_scores` keeps `score_raw` (text, not null) next to `score_min` and `score_max` (nullable, 0–10). Also create a read-only role for the query engines (used in step 07).
- **Mongo:** init creates the 4 collections (`events`, `owner_feedback`, `critic_verdicts`, `incidents`) with indexes on `job` and `round`.
- **Neo4j:** constraints for the node labels in the plan's Cypher block.
- **SeaweedFS:** create the bucket and the prefixes `briefs/`, `concepts/`, `directions/`, `references/` and `postmortems/`.
- **Script:** add `scripts/healthcheck.py`, which connects to all 5 stores using `config.py` and prints OK/FAIL per store.

Update `.env.example` and `config.py` to match the approved ports.

## Outputs

- `docker-compose.yml`.
- `infra/postgres/init.sql`, plus init scripts for Mongo, Neo4j and SeaweedFS under `infra/`.
- `scripts/healthcheck.py`.
- Updated `.env.example` and `config.py`.

## Stop points

- **Ports (to be discussed in the plan):** before writing `docker-compose.yml`, propose 2–3 port maps with a recommendation and stop for the owner's choice.

## Gate

- `docker compose up -d` brings all 5 services up healthy (`docker compose ps` output).
- `uv run python scripts/healthcheck.py` reports 5 OK.
- This gate covers success criterion 1 of the plan.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
