# luperca

Luperca Factory is a dark factory for premium websites. This repo builds its Knowledge Hub (Ledger · Memory · Brain), which turns past runs and the owner's judgment into knowledge the critic queries before it scores.

The source of truth is the project plan: [`sketch/plan.md`](sketch/plan.md).

## Build steps

The hub is built in 12 steps. Each step has a prompt in [`prompts/`](prompts/), ready to paste into a fresh Claude Code session:

1. [`01-build-claude-memory.md`](prompts/01-build-claude-memory.md): create `CLAUDE.md`
2. [`02-scaffold-project.md`](prompts/02-scaffold-project.md): project scaffold
3. [`03-docker-infra.md`](prompts/03-docker-infra.md): Docker Compose + init scripts
4. [`04-old-factory-importer.md`](prompts/04-old-factory-importer.md): old-factory importer (backfill)
5. [`05-pydantic-schemas.md`](prompts/05-pydantic-schemas.md): Pydantic contracts
6. [`06-ingestion-pipeline.md`](prompts/06-ingestion-pipeline.md): ingestion into Qdrant and Neo4j
7. [`07-query-engines.md`](prompts/07-query-engines.md): Ledger, Memory and Brain engines
8. [`08-router-subquestion.md`](prompts/08-router-subquestion.md): router / SubQuestion engine
9. [`09-fastapi-serving.md`](prompts/09-fastapi-serving.md): FastAPI serving
10. [`10-mcp-server.md`](prompts/10-mcp-server.md): MCP server
11. [`11-tests-golden-questions.md`](prompts/11-tests-golden-questions.md): tests + golden questions
12. [`12-critic-consumes-hub.md`](prompts/12-critic-consumes-hub.md): critic wired to the hub

**Rules:**
- Run one prompt at a time, in order. Each prompt ends by reporting its gate, and the owner confirms before the next one starts.
- The owner decides at steps 03 (ports), 06 (chunking and embedding model), 07 (LLM models), 11 (golden questions and agreement target) and 12 (approval before the old factory's critic is changed).
- The prompts create no branches and make no commits; git is left to the owner.
