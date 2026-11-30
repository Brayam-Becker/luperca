# Step 08: Router / SubQuestion engine

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- The three engines from step 07 (`build_ledger_engine`, `build_memory_engine`, `build_brain_engine`).
- `HubQuery`, `HubAnswer` and `SubAnswer` from `luperca_hub.contracts`.
- `sketch/plan.md`: Success Criteria.

## Task

Build `luperca_hub.router`.

- **Engine:** wrap the 3 engines as `QueryEngineTool`s, with descriptions that make routing obvious. Build a `SubQuestionQueryEngine` and return a `HubAnswer` (from `contracts`) built from the sub-question events, so each sub-answer keeps its domain and sources. Respect `HubQuery.domains` when the caller restricts them.
- **Validation:** validate the output with Pydantic. On a validation failure, retry once, then return a typed error.
- **Logging:** log each sub-question and its chosen domain.

## Outputs

- `src/luperca_hub/router/` with a single entry point that takes a `HubQuery` and returns a `HubAnswer` or a typed error.
- A live test for the success-criterion question.

## Stop points

- **Paid LLM calls:** before any batch of paid LLM calls (OpenRouter), estimate the cost (number of calls, model, expected tokens, USD) and wait for the owner's OK.
- If a domain's engine cannot answer its part of the gate question, stop and report it instead of changing the engine.

## Gate

- The success-criterion question from the plan ("What did the owner reject in hero sections, what score did he give, and which references were used in the jobs he approved?") returns a valid `HubAnswer` with `domains_used == {ledger, memory, brain}`.
- It is added as a test marked `@pytest.mark.live`, and `uv run pytest -m live` passes it.
- This gate covers success criterion 3 of the plan.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
