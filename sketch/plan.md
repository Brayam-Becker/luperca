# Luperca Factory — Project Plan

## Vision

Luperca Factory is a dark factory for premium websites. A client brief goes in, and a production-ready site comes out, built by agents with minimal human touch. This first version covers **line C (site)** only. Line D (marketing) joins later. The first market is **Brazil**, and the **US** follows soon after.

The previous factory proved the line can run end to end, but it **does not learn from the owner's judgment**:
- the critic scored 56/60 where the owner gave 1/10;
- approvals and rejections were never stored in a form any agent could query;
- every new job started from zero.

This rebuild has two goals:
1. **A factory that learns.** Every run, score, owner rejection and lesson becomes knowledge that the next run queries before it builds.
2. **A more solid factory, built on RAG concepts.** A Knowledge Hub with three cognitive domains (**Ledger**: facts and numbers; **Memory**: documents and history; **Brain**: relationships) sits at its center, behind typed Pydantic contracts.

This is also a **learning project**. It applies, step by step, the concepts of the AI Data Engineer course:
- **This phase:** W01, Enterprise RAG with LlamaIndex and Pydantic.
- **Later layers:** agents (LangGraph, CrewAI), automation (n8n), observability and evals (LangFuse), a no-code interface (Dify) and a dashboard.

The product is still the site. The hub is the factory's memory.

---

## Architecture: Ledger + Memory + Brain

The Knowledge Hub divides the factory's knowledge into three cognitive domains:

| Domain | Role | Data Store | LlamaIndex Engine | Holds | Example question |
|--------|------|-----------|-------------------|-------|------------------|
| **Ledger** | Facts and numbers | PostgreSQL | `NLSQLTableQueryEngine` | jobs, owner score vs critic score, cost, QA results | "What average score did the owner give to hero sections with video?" |
| **Memory** | Documents and history | Qdrant | `VectorStoreIndex` | briefs, concepts, owner comments, postmortems, rules | "What did the owner say when he rejected template-looking sites?" |
| **Brain** | Relationships | Neo4j | `PropertyGraphIndex` | client → job → section → reference → decision → score | "Which references were used in jobs the owner approved?" |

A `SubQuestionQueryEngine` sits on top. It splits a question into sub-questions, routes each one to the right domain, and merges the answers into a Pydantic-validated response.

**Rules:**
- One engine per domain. The router decides which engine answers.
- Derived, not raw: Qdrant and Neo4j are written only by the ingestion pipeline, never by hand or by the line.

**First consumer: the critic.** Before scoring a site, the critic asks the hub what the owner has already approved and rejected that looks like it. This is where the old factory failed (critic 56/60, owner 1/10). The brief and build stages become consumers in a later phase.

```
Factory line C (brief → concept → build → critic → owner)
        │ emits runs, scores, feedback                ▲
        ▼                                             │ "what did the owner approve/reject like this?"
  Sources (Postgres · Mongo · SeaweedFS) ──► Ingestion ──► Ledger · Memory · Brain ──► Router ──► critic
```

---

## Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| Orchestration | LlamaIndex | 0.12+ | RAG framework (ingestion, retrieval, routing) |
| Contracts | Pydantic | 2.x | Data validation, structured LLM output |
| API | FastAPI | 0.115+ | Serving layer |
| Relational DB | PostgreSQL | 16 | Ledger (structured data) |
| Document DB | MongoDB | 7 | Source: events, owner feedback, critic verdicts, incidents |
| Vector DB | Qdrant | latest | Memory (embeddings, semantic search) |
| Graph DB | Neo4j | 5.x | Brain (relationships) |
| Object Storage | SeaweedFS | latest | Data lake (briefs, concepts, references, postmortems) |
| LLM | OpenRouter | - | Text-to-SQL, sub-question routing, answer synthesis (paid) |
| Embeddings | Local model (HuggingFace) | - | Free, runs on the owner's PC; multilingual (PT + EN) |
| Containerization | Docker Compose | - | Local environment |
| AI Agent | Claude Code | - | Agentic development |
| Protocol | MCP (Model Context Protocol) | - | Expose the hub as a tool for the critic |
| Deploy | Local only | - | The hub serves the factory, which runs on the owner's PC |

**Model choice: mixed.**
- The **LLM is paid**, via OpenRouter, which the old factory already uses. It is used only where reasoning is needed.
- **Embeddings are local and free.** Embedding is the most repetitive work, since every ingested chunk is embedded.

The exact model names are chosen in **Design Decisions**. Before coding, validate the LlamaIndex packages for OpenRouter and for HuggingFace embeddings.

**Deploy:** the course deploys to Railway. Here the deploy is **local only for now**, and moves to the cloud when the factory does.

---

## Data Sources

The course uses a Faker generator. Here the data is the **factory's own history**:
1. **Backfill (now):** an importer reads the old factory's `runs/` folder (`D:\Docs Brayam\Documentos\Luperca\factory\runs\`) and loads it into the three sources.
2. **Live (later):** the new factory emits the same events by itself on every run. The importer is replaced, and the shape of the data stays the same.

**What the old factory really has** (counted on 29/11/2026):
- `runs/` holds 81 folders, but only **16 are real jobs**: aces (+ cine, h1, h2, h3), hari, meteorikah-cine, prem, prem-study, proof-fictional, test-2026-11-07, viver-una, yoh-retro, yoh-ventre-solar. The ~65 folders starting with `_` are test and adversarial runs.
- **Owner judgments are few:** 13 `owner-notes.json` and 4 `owner-notes.md`. The owner score is **free text** (e.g. "build-1 below 3; a hand-made pass reached 3 to 4 of 10"), not a number.
- **Critic judgments:** `judge*.json` per round. These have a numeric total (e.g. 45/60), per-criterion scores, weight and floor, written evidence, and the judge model family.

The hub learns from a small, real dataset. That is acceptable: it is the owner's actual taste.

### PostgreSQL (Ledger): facts and numbers

| Table | From (old factory) | Key fields |
|-------|--------------------|------------|
| `clients` | job folder names | id, name, segment, market (BR/US) |
| `jobs` | `runs/<job>/` | id, client_id, line (C), status, started_at |
| `rounds` | `critic/round-N/`, `review/` | id, job_id, kind (critic/owner), number, at |
| `critic_scores` | `judge*.json` | round_id, criterion, score, weight, floor, below_floor, judge_family |
| `owner_scores` | `owner-notes.json` | round_id, score_raw (text), score_min, score_max (0–10, normalized) |
| `costs` | `cost.jsonl` (3 runs only) | job_id, stage, model, tokens, usd |
| `qa_results` | `qa/` | job_id, check, status |

### MongoDB (events and free-form records)

| Collection | From | Example fields |
|------------|------|----------------|
| `events` | `ledger.jsonl` (8 runs) | job, stage, action, at |
| `owner_feedback` | `owner-notes.json` → `notes[]` | job, round, section, note, tokens (fonts, colors), at, by |
| `critic_verdicts` | `judge*.json` → `scores[].evidence` | job, round, criterion, score, evidence |
| `incidents` | `critic.log`, `HANDOFF.md` | job, kind, message, at |

### SeaweedFS (documents)

| Path | From | Purpose |
|------|------|---------|
| `briefs/<job>.md` | `brief.md` (22) | what the client asked for |
| `concepts/<job>/` | `concepts/`, `concept-pick.json` | the concepts proposed and the one picked |
| `directions/<job>/` | `direction/` (40) | art direction of the job |
| `references/` | references used by jobs | the visual references the owner pointed to |
| `postmortems/` | `docs/journal.md`, `owner-notes.md` | lessons in prose |

### Neo4j (Brain): relationships

```cypher
// Nodes
(:Client {name, segment, market})
(:Job {id, line, status})
(:Round {kind, number})
(:Section {name})              // hero, about, services, footer...
(:Reference {name, url})
(:Concept {name, picked})
(:Token {kind, value})         // font or color
(:Verdict {by, score})         // owner or critic

// Relationships
(:Client)-[:ORDERED]->(:Job)
(:Job)-[:HAS_ROUND]->(:Round)
(:Job)-[:USED_REFERENCE]->(:Reference)
(:Job)-[:PICKED]->(:Concept)
(:Round)-[:JUDGED]->(:Section)
(:Round)-[:GAVE]->(:Verdict)
(:Verdict)-[:ABOUT]->(:Section)
(:Job)-[:USES_TOKEN]->(:Token)
```

**Backfill rules:**
- Skip the `_*` test folders.
- Keep the owner score as raw text **and** as a normalized 0–10 range. The old `metrics.mjs` dropped non-numeric owner scores, and that lost the most valuable signal.
- Tag `proof-fictional` and `test-2026-11-07` as `synthetic`, never as real owner taste.

---

## Build Sequence

| Step | What | Output | Validates |
|------|------|--------|-----------|
| 01 | Create CLAUDE.md | Agent contract | Claude Code understands the project |
| 02 | Scaffold project structure | Directories + configs | Clean architecture |
| 03 | Docker Compose + init scripts | All infra running | `docker compose up` brings the 5 stores healthy |
| 04 | Old-factory importer (replaces the Faker generator) | Backfill of the 16 real jobs | Data appears in all 3 sources |
| 05 | Pydantic schemas | Domain models + API contracts | Type safety established |
| 06 | Ingestion pipeline | LlamaIndex readers + indexing | Data indexed in Qdrant + Neo4j |
| 07 | Query engines | Ledger + Memory + Brain engines | Each domain answers on its own |
| 08 | Router / SubQuestion engine | Intelligent routing | Cross-domain questions work |
| 09 | FastAPI serving | API endpoints | `curl /query` returns JSON |
| 10 | MCP server | Tool exposed for agents | The critic can query the hub |
| 11 | Tests | End-to-end validation | All paths validated |
| 12 | Critic consumes the hub (replaces the deploy step) | Critic wired to the hub | The critic cites the owner's past judgment before scoring |

---

## Success Criteria

The project is **done** when:

1. `docker compose up` brings all services healthy.
2. The importer loads the 16 real jobs of the old factory into the three sources, with test runs skipped and synthetic runs tagged.
3. A single question like *"What did the owner reject in hero sections, what score did he give, and which references were used in the jobs he approved?"* returns a valid Pydantic-validated JSON response that uses data from all three domains.
4. The FastAPI `/docs` shows interactive Swagger documentation.
5. The critic queries the hub via MCP and its verdict cites the owner's past judgment.

_Golden questions (about 15) and the target agreement between critic and owner: to be discussed._

---

## Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Scope | Line C (site) only | Line D (marketing) joins later |
| Market | Brazil first, US next | Current clients are in Brazil |
| Data origin | Backfill from the old factory, then live events | Real owner taste, not invented data |
| First consumer | The critic | Where the old factory failed (critic 56/60, owner 1/10) |
| LLM | OpenRouter (paid) | Already used by the old factory; reasoning only where needed |
| Embeddings | Local, multilingual | Free; the most repetitive work |
| Owner score | Raw text + normalized 0–10 range | The old `metrics.mjs` dropped non-numeric scores |
| Deploy | Local only | The hub serves the factory, which runs on the owner's PC |
| Vector / Graph / Object stores | Qdrant, Neo4j, SeaweedFS | Same as the course, to compare file by file |

_Exact model names, chunking strategy and ports: to be discussed._

---

## Roadmap (course layers W02–W07)

After W01 (this plan), the course's later layers are applied to the factory:

- **W02 (LangGraph):** an agent loop around the line.
- **W03 (CrewAI):** multi-agent roles.
- **W04 (n8n):** a new run triggers re-ingestion.
- **W05 (LangFuse):** observability and evals on critic-vs-owner agreement.
- **W06 (Dify):** a no-code interface.
- **W07 (Dashboard):** factory health and taste over time.

_The order and scope of each layer are discussed when W01 is done._
