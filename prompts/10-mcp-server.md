# Step 10: MCP server

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- The router from step 08 and the critic-context logic behind `POST /critic/context` from step 09.
- `CriticContext`, `OwnerPrecedent` and `HubAnswer` from `luperca_hub.contracts`.
- `CLAUDE.md`.

## Task

Build `luperca_hub.mcp` with the official Python MCP SDK (FastMCP); verify its current API first. It calls the hub in-process and does not go through HTTP.

- **Tools:**
  - `ask_hub(question)`;
  - `owner_precedents(section, description, k=5)`, which returns the `CriticContext`;
  - `job_history(job_id)`.
- **Transport:** stdio. Add a `.mcp.json` example, and explain how to register the server inside the existing "Key References" or "Workflow" section of `CLAUDE.md`. Do not add a new section: `CLAUDE.md` keeps exactly 10 sections.

Tool outputs are Pydantic-validated, and synthetic jobs are excluded from precedents.

## Outputs

- `src/luperca_hub/mcp/` and an entry point to launch the server.
- A `.mcp.json` example.
- MCP registration instructions added inside the existing "Key References" or "Workflow" section of `CLAUDE.md` (no new section).

## Stop points

- None inside this step. If the current MCP SDK API differs from what this prompt assumes in a way that changes the tool signatures, stop and ask the owner.

## Gate

- MCP Inspector, or a Claude Code session with the server registered, lists the 3 tools.
- `owner_precedents("hero", "...")` returns precedents with real owner notes and scores.
- `CLAUDE.md` still has exactly 10 sections, in the original order.

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
