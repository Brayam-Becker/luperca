# Step 09: FastAPI serving

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- The router from step 08 and the engines from step 07.
- `HubQuery`, `HubAnswer`, `CriticContext` and `OwnerPrecedent` from `luperca_hub.contracts`.
- The ingestion CLI from step 06 and `scripts/healthcheck.py` from step 03.
- `docker-compose.yml` and the port map approved in step 03.

## Task

Build `luperca_hub.api`:

- **Endpoints:**
  - `POST /query` (HubQuery → HubAnswer);
  - `POST /query/{domain}` for single-domain questions;
  - `POST /critic/context` (a site description and sections → CriticContext);
  - `GET /health` (status of the 5 stores);
  - `POST /ingest` (triggers a re-ingest; local only).
- **Lifecycle:** build engines once at startup.
- **Errors and docs:** typed error responses, OpenAPI tags and examples from real data.
- **Launch:** `uv run luperca-api`, plus an `api` service in docker compose.

All responses are Pydantic-validated. The API port follows the port map approved in step 03.

## Outputs

- `src/luperca_hub/api/` and the `luperca-api` entry point in `pyproject.toml`.
- An `api` service in `docker-compose.yml`.
- Tests for the endpoints (offline with stubbed engines, plus live).

## Stop points

- None inside this step. If the API port is not covered by the approved port map, propose one and stop for the owner's choice.

## Gate

- `curl -X POST localhost:<port>/query -H "Content-Type: application/json" -d '{"question": ...}'` returns valid JSON.
- `/docs` shows Swagger with all endpoints and examples.
- `/health` is green.
- This gate covers success criterion 4 of the plan.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
