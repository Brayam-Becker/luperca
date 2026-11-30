# Step 06: Ingestion pipeline

You are building Luperca Factory's Knowledge Hub. Read `CLAUDE.md` and `sketch/plan.md` first; they are the source of truth. Do only this step; do not read ahead into later prompts or start their work. Do not create branches or commit. Do not touch the old factory at `D:\Docs Brayam\Documentos\Luperca\factory\` except to read it. If a decision marked "to be discussed" in the plan blocks you, propose options with a recommendation and stop for the owner. Finish by running the step's gate, reporting what passed and what did not with command output, and waiting for the owner's confirmation.

## Inputs

- The sources loaded in step 04: Postgres, Mongo and SeaweedFS.
- `luperca_hub.contracts` from step 05.
- `sketch/plan.md`: the Memory and Brain rows and the Neo4j Cypher block.

## Task

Build `luperca_hub.ingestion` with the CLI `uv run luperca-ingest [--rebuild]`.

- **Memory (Qdrant):**
  - Read docs from SeaweedFS and text fields from Mongo (owner feedback notes, critic evidence, incidents).
  - Run a LlamaIndex `IngestionPipeline` with a splitter and a local HuggingFace multilingual embedding into `QdrantVectorStore`.
  - Metadata on every node: `job`, `round`, `section`, `kind`, `synthetic`, `lang`.
  - **Before coding,** verify the current package names and APIs (`llama-index-vector-stores-qdrant`, `llama-index-embeddings-huggingface`), then propose a chunking strategy and 2–3 candidate embedding models (PT and EN, CPU-friendly), and stop for the owner's choice.
- **Brain (Neo4j):**
  - Build the graph deterministically from Postgres and Mongo, using the plan's nodes and relationships, via `Neo4jPropertyGraphStore`.
  - No LLM extraction in this step; the structure is already known.
- **Behavior:** ingestion is the only writer to Qdrant and Neo4j. It is idempotent (stable node IDs and a docstore for dedupe), and `--rebuild` wipes and reloads.

The embedding model name and chunking parameters come from config, not code.

## Outputs

- `src/luperca_hub/ingestion/` and the `luperca-ingest` entry point in `pyproject.toml`.
- LlamaIndex dependencies added with `uv add`.
- A populated Qdrant collection and Neo4j graph.

## Stop points

- **Chunking and embedding model (to be discussed in the plan):** after verifying the packages, propose a chunking strategy and 2–3 embedding models with a recommendation, and stop for the owner's choice before writing the pipeline.

## Gate

- After ingest, Qdrant point count > 0 and every point has `job` metadata.
- Neo4j has 16 `:Job` nodes, and every owner `:Verdict` links `ABOUT` a `:Section`.
- Re-running adds nothing (show counts before and after the second run).

## Finish

Run the gate. Report each gate item as passed or failed, with the command output. Then stop and wait for the owner's confirmation before reading the next prompt.
