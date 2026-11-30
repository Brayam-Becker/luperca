# Step 04: Old-factory importer (backfill)

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- The old factory's `runs/` folder at `D:\Docs Brayam\Documentos\Luperca\factory\runs\` (read-only).
- `sketch/plan.md`: Data Sources and Backfill rules.
- The running stores and `config.py` from step 03.

## Task

Build `luperca_hub.importer`, a CLI (`uv run luperca-import --source <path> [--dry-run]`) that backfills the old factory's `runs/` into Postgres, Mongo and SeaweedFS.

1. **Survey first.** Read the real files and write `docs/importer-mapping.md`, which maps each source file (`brief.md`, `judge*.json`, `owner-notes.json/.md`, `cost.jsonl`, `ledger.jsonl`, `qa/`, `concepts/`, `direction/`, `critic.log`, `HANDOFF.md`) to a target table, collection or path. Note any shape that differs from the plan.
2. **Skip and tag runs.** Skip every `_*` folder. Tag `proof-fictional` and `test-2026-11-07` as `synthetic=true`. Treat `aces` plus its variants `cine`, `h1`, `h2` and `h3` per the mapping doc, and ask the owner if that is unclear.
3. **Owner scores.** Parse them into `score_raw`, `score_min` and `score_max` (0–10). Free-text ranges like "3 to 4 of 10" become 3/4. Anything unparseable keeps its raw text with null min and max and is listed in the import report. Never drop a score.
4. **Idempotence.** Re-running must not duplicate rows. Use upserts keyed on a natural ID.
5. **Records and report.** Parse into small Pydantic models in `importer/records.py` (step 05 promotes them into `contracts/`). Print a report: jobs imported, skipped and synthetic, rows per table, docs per collection, objects per prefix, and unparsed scores.

`--dry-run` parses everything and prints the report without writing to any store.

## Outputs

- `docs/importer-mapping.md`.
- `src/luperca_hub/importer/` (CLI, `records.py`, the score normalizer, the writers) and the `luperca-import` entry point in `pyproject.toml`.
- Unit tests for the score normalizer under `tests/`.
- Data in Postgres, Mongo and SeaweedFS.

## Stop points

- After the survey, if the mapping of `aces` and its variants (`cine`, `h1`, `h2`, `h3`) is unclear, propose options with a recommendation and stop for the owner's choice.
- If a source shape differs from the plan in a way that changes a table or collection, stop and ask before changing the schema.

## Gate

- 16 real jobs appear in Postgres, with the 2 synthetic ones flagged.
- Every `owner-notes.json` has rows in `owner_scores` (Postgres) and documents in `owner_feedback` (Mongo).
- A second run changes nothing (show the report from both runs).
- There are unit tests for the score normalizer, using real examples from the notes, and they pass.
- This gate covers success criterion 2 of the plan.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
