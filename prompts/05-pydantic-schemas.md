# Step 05: Pydantic schemas (contracts)

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- `src/luperca_hub/importer/records.py` and its tests from step 04.
- `docs/importer-mapping.md`.
- `sketch/plan.md`: the three domains, the data sources and the Neo4j schema.

## Task

Create `luperca_hub.contracts`, split into three layers:

- **Domain models:** Client, Job, Round, CriticScore, OwnerScore (with raw text plus a validated 0–10 range, `min <= max`), OwnerFeedback, CriticVerdict, Incident, Reference, Concept, Token. Promote the importer's records into these and make the importer use them.
- **Query contracts:** `HubQuery(question, domains: optional filter, job_id: optional)`, plus `HubAnswer(answer, sub_answers: list[SubAnswer(domain, question, answer, sources)], domains_used)`. Each source is typed per domain: an SQL row ref, a chunk id with a score, or a graph path. The domain is an enum of `ledger`, `memory` and `brain`.
- **Critic contract:** `OwnerPrecedent(job, section, owner_score, note, similarity)` and `CriticContext(precedents, summary)`.

Use `model_config = ConfigDict(extra="forbid")` on the API-facing models.

Add `scripts/export_schemas.py`, which writes the JSON schema of every API-facing model to `docs/schemas/`.

## Outputs

- `src/luperca_hub/contracts/` (domain, query and critic modules).
- The importer refactored to use `contracts` (`records.py` removed or reduced to re-exports).
- `tests/contracts/`.
- `scripts/export_schemas.py` and `docs/schemas/*.json`.

## Stop points

- None inside this step. If promoting a record would change what the importer writes to the stores, stop and ask the owner first.

## Gate

- `uv run pytest tests/contracts` covers validation edge cases (min > max rejected, unknown domain rejected) and passes.
- The importer still passes its tests.
- `uv run python scripts/export_schemas.py` writes the schemas to `docs/schemas/`.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
