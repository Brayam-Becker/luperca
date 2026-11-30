# Step 12: Critic consumes the hub

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

This is the only step that may change the old factory, and only after the owner approves it in the stop point below.

## Inputs

- The old factory's critic code and prompt at `D:\Docs Brayam\Documentos\Luperca\factory\` (read-only until approval).
- The MCP server from step 10 (`owner_precedents`) and `POST /critic/context` from step 09.
- The owner scores in Postgres, and the agreement metric from `docs/eval-baseline.md` (step 11).

## Task

Wire the factory's critic to the hub.

1. Read the old critic's code and prompt in the old factory (read-only). Explain where scoring happens.
2. Propose the change: before scoring, call `owner_precedents` via MCP (or `/critic/context`) and add to the critic prompt an "Owner precedent" block that the verdict must cite. **Stop for owner approval** before editing anything in the old factory. The owner decides where the change lives: in place, or in a copy.
3. After approval, implement it. Then re-run the critic on 2–3 past jobs that have owner scores and compare the critic's score with the owner's before and after.

## Outputs

- The critic change, in the location the owner chose.
- `docs/critic-vs-owner.md` with the before/after comparison.

## Stop points

- After step 2 above: propose the change and stop for the owner's approval and choice of location (in place or in a copy). Edit nothing in the old factory before that.
- **Paid LLM calls:** before any batch of paid LLM calls (OpenRouter), such as the before/after critic re-runs, estimate the cost (number of calls, model, expected tokens, USD) and wait for the owner's OK.

## Gate

- The critic verdict JSON contains a `precedents_cited` field with real owner notes.
- The before/after comparison is in `docs/critic-vs-owner.md`.
- Success criterion 5 of the plan is met.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation.
