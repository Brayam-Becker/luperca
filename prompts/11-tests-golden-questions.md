# Step 11: Tests + golden questions

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- All code from steps 02–10 and the existing tests.
- The data in the stores (for golden answers).
- `sketch/plan.md`: Success Criteria and the note on golden questions and the critic-owner agreement target.

## Task

Complete the test suite:

- **Unit tests:** normalizer, contracts, importer mapping.
- **Integration tests:** importer → stores, ingestion counts and idempotence. Use a compose-based fixture.
- **Live tests:** engines, router, API, MCP (`@pytest.mark.live`, which needs `OPENROUTER_API_KEY`).
- **Golden questions:** draft ~15 golden questions across the 3 domains and cross-domain, each with an expected answer taken from the data. Stop for owner review, then save them to `tests/golden/questions.yaml` with a runner that scores pass/fail.
- **Agreement target:** propose a critic-owner agreement metric and target and stop for the owner's choice. Examples: rank correlation, or the share of rounds where the critic and the owner fall on the same side of a pass threshold.
- **Commands:** `uv run pytest` runs offline tests by default, and `-m live` runs the rest.

## Outputs

- New and completed tests under `tests/` (unit, integration, live).
- `tests/golden/questions.yaml` and the golden runner.
- `docs/eval-baseline.md` with the golden score and the agreed agreement metric and target.

## Stop points

- **Golden questions (to be discussed in the plan):** after drafting them with expected answers, stop for the owner's review before saving them.
- **Agreement target (to be discussed in the plan):** propose 2–3 metrics and targets with a recommendation, and stop for the owner's choice.
- **Paid LLM calls:** before any batch of paid LLM calls (OpenRouter), such as the live tests or the golden runner, estimate the cost (number of calls, model, expected tokens, USD) and wait for the owner's OK.

## Gate

- All offline tests pass (`uv run pytest`).
- The golden runner reports its score.
- The result is recorded in `docs/eval-baseline.md`.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
