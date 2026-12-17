# Aura architecture

## Supported runtime

The supported backend is the Python + FastAPI application in `apps/api/app`. The TypeScript/Fastify bootstrap in `apps/api/src` is legacy reference code and is not a supported startup path. FastAPI generates the interactive API reference at `/docs` and its OpenAPI schema at `/openapi.json`.

## System architecture

```mermaid
flowchart LR
    Browser[Browser]
    Web[React + Vite client]
    API[FastAPI application]
    Auth[Auth service and repository]
    Memory[Memory service and repository]
    Enrichment[Enrichment service]
    EnrichmentWorker[Enrichment polling worker]
    EmbeddingWorker[Embedding polling worker]
    Similarity[Similarity service and repository]
    EmbedProvider[OpenAI or optional local embedding provider]
    OpenAI[OpenAI Responses API]
    DB[(PostgreSQL)]

    Browser --> Web
    Web -->|Bearer token + JSON| API
    API --> Auth
    API --> Memory
    API -->|enqueue direct background task| Enrichment
    API --> EnrichmentWorker
    API --> EmbeddingWorker
    API --> Similarity
    Auth --> DB
    Memory --> DB
    Enrichment --> OpenAI
    EnrichmentWorker --> Enrichment
    EnrichmentWorker --> DB
    EmbeddingWorker --> EmbedProvider
    EmbeddingWorker --> DB
    Similarity --> EmbedProvider
    Similarity --> DB
```

The FastAPI lifespan starts separate enrichment and embedding polling workers in every API process and cancels both during shutdown. Enrichment also has a short-lived FastAPI background task for newly created or content-updated memories. Durable database claims coordinate work across API processes; there is no separate worker process or Redis queue. PostgreSQL with the pgvector extension is the supported runtime database; SQLite is used for isolated unit and API tests.

## Code boundaries

- **Web (`apps/web`)** renders the browser experience and calls the API through its typed client.
- **Routes (`apps/api/app/api/routes`)** parse HTTP requests, resolve authenticated-user dependencies, select response schemas/statuses, and delegate work.
- **Schemas (`apps/api/app/schemas`)** validate request values and define response contracts. FastAPI publishes these through OpenAPI.
- **Services (`apps/api/app/services`)** implement authentication, memory, chat, enrichment, embedding, similarity search, worker, and cost-calculation behavior.
- **Repositories (`apps/api/app/repositories`)** own SQLAlchemy queries and writes, including atomic enrichment and embedding claims, similarity retrieval, and usage records.
- **Models (`apps/api/app/models`)** map users, sessions, memories, enrichment and embedding state, manual overrides, attempt history, and chat usage windows to database tables.
- **Core (`apps/api/app/core`)** owns settings, database sessions, password/token security, and authenticated-user dependencies.
- **Migrations (`apps/api/migrations/versions`)** define schema evolution. Apply them with Alembic before serving traffic.
- **Contracts (`packages/contracts`)** contains shared TypeScript types for JavaScript workspaces. Python Pydantic schemas remain authoritative for the API.

## Authentication and authorization

Registration and login create random opaque bearer tokens. Aura stores a SHA-256 hash of each token in `user_sessions`; passwords are stored as salted PBKDF2-SHA256 hashes. Protected memory and chat routes resolve the current user from the bearer token, and memory repository reads, edits, and deletes are scoped to that user. Unknown and non-owned memory IDs both return `404`.

`Memory.user_id` is indexed but does not currently have a database foreign key to `users`; memory ownership is enforced by application queries. User sessions and chat usage rows do have user foreign keys with cascade deletion. Chat requests require authentication and use a per-user rolling usage window persisted in PostgreSQL, shared across API instances.

## Memory and enrichment lifecycle

Memory title, content, category, and favorite state are stored in `memories`. The user-provided `content` remains authoritative and is not rewritten by AI enrichment or manual metadata correction. `Memory.category` is the user's original memory category; `MemoryEnrichment.category` is an AI-generated classification, and the API response's `category` field on the enrichment endpoint is the effective enrichment category after any manual override.

Creating a memory creates a pending enrichment generation and schedules immediate background processing. Changing the memory content creates a new pending generation with a new SHA-256 source-content hash. Other memory updates do not trigger enrichment. The worker atomically claims eligible work, records an attempt, calls the OpenAI Responses API, validates strict structured JSON, and persists metadata only if the current memory still matches the claimed content hash. A stale result is discarded while usage from the provider attempt is retained.

The persisted lifecycle is `pending`, `processing`, `completed`, and `failed`. At most three application-level attempts are made per generation. Retryable failures use jittered delays around five and thirty seconds. Each claim receives a 90-second lease; expired claims can be recovered, and an expired final attempt becomes failed. Provider timeout is 40 seconds and SDK automatic retries are disabled. Refusals and validation errors are terminal; incomplete output and transient network/provider errors can be retried. Details are in [the API guide](../apps/api/README.md#memory-enrichment-and-manual-metadata-correction).

```mermaid
stateDiagram-v2
    [*] --> pending: create or content change
    pending --> processing: atomic worker claim
    failed --> processing: due retry claim
    processing --> completed: valid response and source hash matches
    processing --> failed: terminal failure or exhausted attempts
    processing --> processing: expired lease reclaimed with attempts remaining
    processing --> failed: final lease expires
```

## Manual metadata corrections

Manual values are stored separately in `memory_enrichment_overrides` as a JSON object keyed by metadata field. The enrichment API returns effective values by applying these overrides over the AI fields, and returns sorted `manual_fields` to identify manually managed values. Nullable scalar overrides can explicitly clear a value; empty arrays clear tags or entities. `clear_overrides` restores the AI-generated value. Corrections do not modify the original memory content and survive retries and content-triggered re-enrichment.

```mermaid
flowchart LR
    A[AI metadata in memory_enrichments] --> E[Effective enrichment response]
    O[Per-field JSON overrides] -->|override matching keys| E
    E -->|manual_fields identifies keys| C[Read-only frontend display]
    U[Authenticated correction request] --> O
    U -. never changes .-> M[Original memory content]
```

## Structured enrichment and token/cost tracking

The enrichment client calls the OpenAI Responses API with strict JSON Schema output. The application validates returned content through `MemoryEnrichmentV1`; the active model is `gpt-5-mini`, schema version is `1.0.0`, and prompt versions are maintained in `apps/api/app/prompts/memory_enrichment/registry.py`.

Every claimed provider attempt has an audit row in `memory_enrichment_attempts`. When supplied by the provider, rows retain input, output, total, cached-input, cache-write-input, and reasoning-output token counts, response/request identifiers, model, status, outcome, and timestamps. Estimated USD cost is calculated with decimal arithmetic from configured per-million rates and the exact returned model. The rates and pricing version are snapshotted per attempt. Missing or incomplete usage/rates result in a null estimate; estimates are not actual billed amounts. Attempt rows contain a source content hash, not memory text. Deleting a memory clears the nullable usage memory reference while retaining usage history.

No token/cost reporting API or frontend usage screen currently exists. See [the database reference](database.md#memory-enrichment-and-embedding-tables) for persisted fields and [operations](operations.md#pricing-configuration) for the rate configuration format.

## Memory embedding and semantic search

Memory creation and title/content changes enqueue durable embedding work for the configured provider/model/dimensions strategy. Relevant effective-summary changes also enqueue work. Each strategy has a row in `memory_embeddings`, uniquely identified by memory, provider, model, and dimensions. The row tracks desired and indexed fingerprints/input versions separately, lease and retry state, metadata snapshots, and the last successfully indexed vector. Re-indexing and terminal failure preserve that prior vector; search excludes it unless it is current for the desired fingerprint and input version.

The worker claims pending or due retry work using an atomic database claim, a claim token, and a lease. PostgreSQL claims use `FOR UPDATE SKIP LOCKED`. Provider calls happen outside database transactions. The worker rebuilds input from the current memory and effective enrichment values, verifies the fingerprint before submission, then verifies again before indexing so stale results cannot replace newer source data. The worker polls every second, uses a 90-second lease, and allows at most three attempts with retry delays around five and thirty seconds plus jitter. Startup synchronization detects missing or outdated indexing work. `AURA_EMBEDDING_WORKER_CONCURRENCY` controls worker concurrency per API process (default 2, range 1–10).

Input format `memory-v1` is built by `app/services/embedding_input.py` from fixed-order title, original content, and effective summary fields. Text is Unicode NFC-normalized, line endings become LF, and outer whitespace is trimmed. The canonical ordered JSON source is SHA-256 fingerprinted; rendered labeled text is sent to the provider. A manual effective summary is used immediately, even while enrichment is pending or failed. An AI summary is used when enrichment is complete. Original content and enrichment records remain separate and are not overwritten by indexing.

OpenAI is the default provider (`text-embedding-3-small`, 1536 dimensions). The optional `sentence-transformers` provider defaults to `sentence-transformers/all-MiniLM-L6-v2` at 384 dimensions and requires the API's `local-embeddings` optional dependency. PostgreSQL stores vectors using native pgvector. Search is exact cosine similarity, currently without HNSW or IVFFlat production indexes.

`POST /memories/search` embeds the query through the configured provider and retrieves only current vectors for the authenticated user and the exact configured strategy. Category, tags, entities, and minimum-importance filters are applied in SQL. Results are ordered by cosine distance, then memory ID; the returned similarity is `1 - cosine_distance`. This endpoint is distinct from `GET /memories?query=...`, which performs keyword matching. Semantic search is not exposed in the web UI. Phase 3 does not implement RAG answer generation, voice, or agents.

Every embedding worker claim is recorded in `memory_embedding_attempts`, separately from enrichment attempts. Provider outcome and indexing outcome are independent. Provider-reported tokens and request ID are retained when available; pricing version/rate snapshots support Decimal estimated-cost calculation. Unknown usage or cost remains null, and estimated cost is distinct from actual billed cost. Local embedding attempts are audited with no fabricated provider tokens or cost. Audit rows retain history after memory deletion (`memory_id` becomes null) and do not contain source text, vectors, API keys, or raw provider response bodies. There is no user-facing usage/cost report.

## Errors and observability

HTTP errors use a JSON body with `detail` and `code`. Responses include `X-Request-ID`. Request logs record request ID, method, path, response status, and duration; unexpected failures additionally record exception type. Request bodies, query strings, credentials, and memory content are not logged by request middleware. Enrichment logs identify the memory and attempt and log exception traces; provider exceptions are wrapped in application-level errors before being stored as short error codes in enrichment state.

## Decisions and references

- PostgreSQL is the supported persistence store; SQLAlchemy uses synchronous sessions in API routes and short-lived worker sessions.
- Enrichment jobs and usage history are persisted in PostgreSQL so work can survive API restarts.
- Manual metadata is kept as a separate override layer so retries cannot overwrite a user's correction.
- Memory-list search remains deterministic case-insensitive text matching across title and content. Authenticated semantic vector search is available separately through `POST /memories/search`; RAG answer generation is not implemented.
- Redis is provisioned for local development but is not currently connected to API behavior.

See [database schema](database.md), [operations](operations.md), [API guide](../apps/api/README.md), and [ADR 0001](adr/0001-durable-enrichment-and-audit.md).
