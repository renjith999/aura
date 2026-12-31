# Aura API

The supported backend is the Python + FastAPI application in `app/`. The TypeScript/Fastify bootstrap in `src/` is legacy reference code and is not used to run the API.

## Quick start

Requirements: Python 3.13, [uv](https://docs.astral.sh/uv/), and PostgreSQL 16 or newer with pgvector installed and available to the migration role. The plain PostgreSQL image in the repository Compose file does not include pgvector; follow the [root quick start](../../README.md#quick-start) to start a pgvector-enabled local database. From the repository root:

```bash
cp apps/api/.env.example apps/api/.env
# Start/configure a pgvector-enabled PostgreSQL database as described above.
uv sync --project apps/api --group dev
cd apps/api
uv run alembic upgrade head
uv run python -m app
```

The API listens on `http://localhost:8000` by default. The local web client can be started separately with `pnpm --filter @aura/web dev`, or both apps can be started from the repository root with `pnpm dev` after `pnpm install`.

- Health check: `GET /health`
- Interactive API reference: `/docs`
- OpenAPI schema: `/openapi.json`

The interactive reference is generated from the FastAPI routes and schemas. Use it to inspect the live contract while developing.

## API endpoints

### Health

`GET /health` is public and does not require a database account or bearer token.

```json
{ "status": "ok" }
```

### Authentication

Passwords must be 12–1024 characters. Registration normalizes email to lowercase and returns a bearer token, so a separate login is not needed immediately after registering.

| Method | Path             | Behavior                                               |
| ------ | ---------------- | ------------------------------------------------------ |
| `POST` | `/auth/register` | Create an account and session; returns `201`           |
| `POST` | `/auth/login`    | Verify credentials and create a session; returns `200` |
| `POST` | `/auth/logout`   | Revoke the current bearer token; returns `204`         |

Register request:

```json
{ "email": "you@example.com", "password": "a-long-unique-passphrase" }
```

Register and login both return this shape (with generated values):

```json
{
  "access_token": "<access-token>",
  "token_type": "bearer",
  "expires_in": 86400,
  "user": { "id": "<user-id>", "email": "you@example.com" }
}
```

Send the token as `Authorization: Bearer <access-token>` to memory endpoints. Tokens expire after `ACCESS_TOKEN_TTL_SECONDS` (default `86400`); logging out revokes the token immediately.

### Memories

All memory endpoints require a valid bearer token. Reads and writes are scoped to the signed-in user. Unknown IDs and IDs owned by another user both return `404`.

| Method   | Path                               | Behavior                                      |
| -------- | ---------------------------------- | --------------------------------------------- |
| `POST`   | `/memories`                        | Create a memory; returns `201`                |
| `GET`    | `/memories`                        | List and filter the signed-in user's memories |
| `GET`    | `/memories/{memory_id}`            | Retrieve one owned memory                     |
| `GET`    | `/memories/{memory_id}/enrichment` | Read enrichment status and effective metadata |
| `PATCH`  | `/memories/{memory_id}/enrichment` | Correct supported metadata fields             |
| `PATCH`  | `/memories/{memory_id}`            | Update one or more memory fields              |
| `DELETE` | `/memories/{memory_id}`            | Delete one owned memory; returns `204`        |

Create request:

```json
{
  "title": "Project note",
  "content": "Remember this exactly.",
  "category": "work",
  "is_favorite": false
}
```

`title` is required and limited to 200 characters. `content` is required. Both must contain a non-whitespace character. `category` defaults to `uncategorized` and is limited to 100 characters; `is_favorite` defaults to `false`.

Create, retrieve, and update responses use this shape:

```json
{
  "id": "<memory-id>",
  "title": "Project note",
  "content": "Remember this exactly.",
  "category": "work",
  "is_favorite": false,
  "user_id": "<user-id>",
  "created_at": "2026-01-01T12:00:00Z",
  "updated_at": "2026-01-01T12:00:00Z"
}
```

`PATCH` accepts any non-empty subset of `title`, `content`, `category`, and `is_favorite`. An empty patch or blank text value is invalid.

`GET /memories` supports these optional query parameters:

| Parameter     | Meaning                                          | Limits/default            |
| ------------- | ------------------------------------------------ | ------------------------- |
| `query`       | Case-insensitive text match in title and content | Up to 2000 characters     |
| `category`    | Exact category match                             | 1–100 characters          |
| `is_favorite` | Filter by favorite status                        | `true` or `false`         |
| `limit`       | Maximum number of results                        | 1–200; default `100`      |
| `offset`      | Number of rows to skip                           | 0 or greater; default `0` |

Results are ordered by newest creation time, then by ID for stable ordering. For example:

```bash
curl 'http://localhost:8000/memories?query=project&category=work&is_favorite=false&limit=20&offset=0' \
  -H 'Authorization: Bearer <access-token>'
```

## Memory enrichment and manual metadata correction

Creating a memory schedules enrichment and creates a durable `pending` generation. A change to the memory's `content` schedules a new generation; edits to title, category, or favorite state do not. Enrichment never changes the original memory content. The API worker polls PostgreSQL every second, and a direct FastAPI background task also attempts newly queued work promptly. Each API process runs a poller; atomic row locking coordinates claims across processes.

`GET /memories/{memory_id}/enrichment` returns the lifecycle status and effective metadata. Both the memory and its enrichment record must exist and belong to the authenticated user. Unknown or non-owned memories return `404`; an existing memory whose enrichment row is not available also returns `404` for the enrichment resource.

```json
{
  "memory_id": "<memory-id>",
  "status": "completed",
  "attempt_count": 1,
  "last_error": null,
  "next_retry_at": null,
  "completed_at": "2026-11-18T12:00:00Z",
  "summary": "Planning the Aura API release.",
  "category": "project",
  "memory_type": "goal",
  "tags": ["aura", "api"],
  "entities": [{ "name": "Aura", "entity_type": "other" }],
  "importance": 4,
  "manual_fields": ["summary"]
}
```

The enrichment response's `category` is the effective enrichment classification. It is distinct from `category` in the memory resource, which is the original user-provided memory category. `summary`, `category`, `memory_type`, `tags`, `entities`, and `importance` are effective metadata values: the backend overlays manual corrections on AI-generated values and reports the corrected field names in `manual_fields`. Clients should display these effective values directly and must not reconstruct overrides. Attempt token usage and cost are stored for audit but are not returned by this API.

Statuses are `pending`, `processing`, `completed`, and `failed`. The response exposes the application attempt count, short error code, next retry time, and completion time where applicable. There are at most three application attempts per generation. Retryable failures are retried after jittered delays around 5 and 30 seconds. The request timeout is 40 seconds, the lease is 90 seconds, and SDK automatic retries are disabled. Incomplete responses and transient network/provider failures are retryable; refusals and structured-output validation failures are terminal. See [the lifecycle diagram](../../docs/architecture.md#memory-and-enrichment-lifecycle) and [operations notes](../../docs/operations.md#worker-behavior-and-recovery).

### Correct effective metadata

`PATCH /memories/{memory_id}/enrichment` accepts one or more metadata fields. Extra fields are rejected. Categories are `personal`, `work`, `learning`, `project`, `finance`, `health`, or `other`; memory types are `fact`, `preference`, `goal`, `achievement`, `event`, `decision`, `instruction`, or `other`. Summary is trimmed, nonblank, and at most 500 characters. Tags are normalized and limited to 10 entries of up to 64 characters. Entities are limited to 20 entries; each name is trimmed, nonblank, and at most 100 characters, with an `entity_type` from `person`, `organization`, `technology`, `product`, `location`, `certification`, `role`, or `other`. Importance is an integer from 1 to 5.

To set fields manually:

```bash
curl -X PATCH 'http://localhost:8000/memories/<memory-id>/enrichment' \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <access-token>' \
  -d '{"summary":"Reviewed project goal","tags":["Aura API","release"]}'
```

A scalar may be set to `null` to explicitly clear that effective value. Use an empty array (`[]`) to clear tags or entities; `null` is invalid for collections. To remove a manual override and restore the AI-generated value, list the field in `clear_overrides`:

```json
{ "clear_overrides": ["summary", "tags"] }
```

`clear_overrides` supports `summary`, `category`, `memory_type`, `tags`, `entities`, and `importance`. A request must set or clear at least one field and cannot set and clear the same field at once. Corrections are stored separately from AI values and remain effective across retries and content-triggered re-enrichment. These endpoints never edit the original memory content.

### Chat

`POST /chat` accepts `{"message":"..."}` (up to `CHAT_MAX_INPUT_CHARACTERS` characters, 4000 by default) and returns `{"response":"..."}`. It requires a valid `Authorization: Bearer <access-token>` header and `OPENAI_API_KEY`; missing or invalid authentication returns `401`, and a missing key returns `503` with code `unavailable`. Each user can make 10 requests per 60-second window by default. The window starts with the first accepted request; subsequent accepted requests do not move its start, and it resets after the configured duration. The limit is stored as one usage-window row per user in PostgreSQL, so it is shared across API workers and survives restarts. When exceeded, the API returns `429` with code `rate_limited` and a `Retry-After` header. Configure the per-user request count and window with `CHAT_RATE_LIMIT_PER_MINUTE` and `CHAT_RATE_LIMIT_WINDOW_SECONDS`. Provider calls are capped at 1000 output tokens by default (`CHAT_MAX_OUTPUT_TOKENS`). Provider failures return `502` with code `upstream_error`.

## Errors and request IDs

Errors have a stable JSON shape and retain the `detail` field:

```json
{ "detail": "Request validation failed.", "code": "validation_error" }
```

| HTTP status                                                                                                                                                                                                                                                      | Code               | Typical cause                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | ---------------------------------------------------- |
| `401`                                                                                                                                                                                                                                                            | `unauthorized`     | Missing, invalid, expired, or revoked bearer token   |
| `404`                                                                                                                                                                                                                                                            | `not_found`        | Resource does not exist or is not owned by this user |
| `409`                                                                                                                                                                                                                                                            | `conflict`         | An account already exists                            |
| `422`                                                                                                                                                                                                                                                            | `validation_error` | Invalid request body or query parameter              |
| `429`                                                                                                                                                                                                                                                            | `rate_limited`     | Per-user chat request limit exceeded                 |
| `500`                                                                                                                                                                                                                                                            | `internal_error`   | Unexpected server failure                            |
| `502`                                                                                                                                                                                                                                                            | `upstream_error`   | Chat provider failure                                |
| `503`                                                                                                                                                                                                                                                            | `unavailable`      | Chat is not configured                               |
| Every response includes `X-Request-ID`. Request logs include the ID, method, path, status, and duration; unexpected errors also include the exception type. Request bodies, query strings, authorization headers, credentials, and note contents are not logged. |

## Runtime configuration

Settings are loaded from environment variables or `apps/api/.env`; environment variables take precedence. The checked-in `apps/api/.env.example` is the local template.

| Setting                                                                                                                                                                                                                        | Default                                  | Notes                                                                                     |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------- | ----------------------------------------------------------------------------------------- |
| `APP_NAME`                                                                                                                                                                                                                     | `Aura API`                               | FastAPI title                                                                             |
| `APP_VERSION`                                                                                                                                                                                                                  | `0.1.0`                                  | API version shown in docs                                                                 |
| `ENVIRONMENT`                                                                                                                                                                                                                  | `development`                            | `development`, `test`, or `production`                                                    |
| `API_PORT`                                                                                                                                                                                                                     | `8000`                                   | Must be 1–65535                                                                           |
| `LOG_LEVEL`                                                                                                                                                                                                                    | `INFO`                                   | DEBUG, INFO, WARNING, ERROR, or CRITICAL                                                  |
| `DATABASE_URL`                                                                                                                                                                                                                 | Local PostgreSQL URL                     | Must be a valid SQLAlchemy URL                                                            |
| `EMBEDDING_PROVIDER`                                                                                                                                                                                                           | `openai`                                 | `openai` uses the billed OpenAI API; `sentence-transformers` runs locally.                |
| `OPENAI_EMBEDDING_MODEL`                                                                                                                                                                                                       | `text-embedding-3-small`                 | OpenAI embeddings model.                                                                  |
| `OPENAI_EMBEDDING_DIMENSIONS`                                                                                                                                                                                                  | `1536`                                   | OpenAI vector size; validate against the selected model.                                  |
| `SENTENCE_TRANSFORMERS_MODEL`                                                                                                                                                                                                  | `sentence-transformers/all-MiniLM-L6-v2` | Local model; defaults to 384 dimensions.                                                  |
| `SENTENCE_TRANSFORMERS_DIMENSIONS`                                                                                                                                                                                             | `384`                                    | Required configured vector size for the selected local model; provider output must match. |
| `AURA_EMBEDDING_WORKER_CONCURRENCY`                                                                                                                                                                                            | `2`                                      | Embedding jobs processed concurrently per API process; must be between 1 and 10.          |
| `OPENAI_API_KEY`                                                                                                                                                                                                               | Empty                                    | Optional at startup; required for `/chat` and provider-backed memory enrichment           |
| `OPENAI_PRICING_VERSION`                                                                                                                                                                                                       | `unconfigured`                           | Version label copied into each enrichment attempt record                                  |
| `OPENAI_MODEL_PRICING`                                                                                                                                                                                                         | `{}`                                     | JSON model-to-rate map; unset rates leave cost estimates unavailable                      |
| `OPENAI_EMBEDDING_PRICING_VERSION`                                                                                                                                                                                             | `unconfigured`                           | Embedding-only pricing version snapshotted with each attempt.                             |
| `OPENAI_EMBEDDING_MODEL_PRICING`                                                                                                                                                                                               | `{}`                                     | JSON map keyed by exact returned model; `input_per_million` is required for an estimate.  |
| `ACCESS_TOKEN_TTL_SECONDS`                                                                                                                                                                                                     | `86400`                                  | Must be 1–2592000                                                                         |
| `CHAT_RATE_LIMIT_PER_MINUTE`                                                                                                                                                                                                   | `10`                                     | Requests allowed per user during the window                                               |
| `CHAT_RATE_LIMIT_WINDOW_SECONDS`                                                                                                                                                                                               | `60`                                     | Chat usage window duration in seconds                                                     |
| `AURA_QUERY_EMBEDDING_RATE_LIMIT_PER_MINUTE`                                                                                                                                                                                   | `20`                                     | Per-user semantic-search requests per query-embedding window; valid range 1–1000. Primary environment variable; Settings alias: `query_embedding_rate_limit_per_minute`. |
| `AURA_QUERY_EMBEDDING_RATE_LIMIT_WINDOW_SECONDS`                                                                                                                                                                               | `60`                                     | Query-embedding window in seconds; valid range 1–86400. Primary environment variable; Settings alias: `query_embedding_rate_limit_window_seconds`. |
| `CHAT_MAX_INPUT_CHARACTERS`                                                                                                                                                                                                    | `4000`                                   | Maximum characters per chat message                                                       |
| `CHAT_MAX_OUTPUT_TOKENS`                                                                                                                                                                                                       | `1000`                                   | Maximum provider output tokens per chat request                                           |
| `WEB_ORIGIN`                                                                                                                                                                                                                   | `http://localhost:5173`                  | HTTP(S) browser origin allowed by CORS                                                    |

For each query-embedding setting, the uppercase name is the documented environment variable. The matching lower-case name is also accepted by `Settings` as an alternate setting name.
| Production requires `ENVIRONMENT=production` and an explicitly configured server database URL; SQLite is rejected. The OpenAI key and database URL are held as redacted secret settings. Invalid settings fail during startup. |

For local embeddings, set `EMBEDDING_PROVIDER=sentence-transformers`, configure `SENTENCE_TRANSFORMERS_DIMENSIONS` to match the selected model, and install the optional dependency with `uv sync --project apps/api --extra local-embeddings`. Local mode does not call the OpenAI embeddings API; it downloads and runs the selected model on the host. OpenAI remains the default and requires `OPENAI_API_KEY` when the embedding service is constructed. Each provider/model/dimension combination has separate durable state, so model changes can coexist during re-indexing.

OpenAI embedding indexing and semantic search require `OPENAI_API_KEY`; the key is
optional at process startup and is not needed with the local provider.

## Architecture

Routes in `app/api/routes/` handle HTTP input, authentication dependencies, status codes, and response schemas. Authentication and memory routes delegate to services in `app/services/`; services apply application rules and call SQLAlchemy repositories in `app/repositories/`. Models in `app/models/` map to PostgreSQL tables. Request and response models live in `app/schemas/`. Database engine and session creation are in `app/core/database.py`; settings and bearer-token validation are in `app/core/`.

Database engine and session creation are isolated in `app/core/database.py`; environment-backed application settings are defined in `app/core/config.py`. Routes receive a database session through `get_db_session`, and service-level behavior can be exercised directly without an HTTP client.

## Memory API

The memory API stores exact user text in PostgreSQL. Apply schema migrations before using it:

```bash
cd apps/api
uv run alembic upgrade head
```

The AURA-68 migration requires PostgreSQL with permission to run `CREATE EXTENSION` and an installable pgvector extension package. It enables `vector` with `IF NOT EXISTS`, migrates existing JSONB vectors, and does not remove the shared extension on downgrade. Downgrading the embedding schema is refused while embedding rows exist because the old single-strategy table cannot preserve multiple model identities and the canonical input snapshots are intentionally not stored. SQLite uses a JSON SQLAlchemy type only for unit tests; it does not validate or replace the PostgreSQL vector migration.

Create an account and sign in through `/auth/register` and `/auth/login`. Passwords are stored as salted PBKDF2-SHA256 hashes. Sign-in returns a random opaque bearer token; only its SHA-256 hash is stored in PostgreSQL. Tokens expire after `ACCESS_TOKEN_TTL_SECONDS` (default `86400`); `POST /auth/logout` revokes the current token. Clients send the token in the `Authorization: Bearer <access-token>` header. No signing secret is needed because tokens are random and validated against the database.

For the local React client, `WEB_ORIGIN` sets the allowed browser origin and defaults to `http://localhost:5173`. The client API URL can be set with `VITE_API_URL`.

The memory routes require a valid bearer token and scope each read, update, and delete to the signed-in user. The API supports:

| Method   | Path                               | Behavior                                                                                  |
| -------- | ---------------------------------- | ----------------------------------------------------------------------------------------- |
| `POST`   | `/memories`                        | Create a memory; returns `201`                                                            |
| `GET`    | `/memories`                        | List memories; optional `query`, `category`, `is_favorite`, `limit`, and `offset` filters |
| `POST`   | `/memories/search`                 | Search owned memories by semantic similarity and optional enrichment metadata filters     |
| `GET`    | `/memories/{memory_id}`            | Retrieve one owned memory                                                                 |
| `GET`    | `/memories/{memory_id}/enrichment` | Retrieve status, retry details, and effective metadata                                    |
| `PATCH`  | `/memories/{memory_id}/enrichment` | Correct supported enrichment metadata fields                                              |
| `PATCH`  | `/memories/{memory_id}`            | Update title, content, category, or favorite status                                       |
| `DELETE` | `/memories/{memory_id}`            | Delete one owned memory; returns `204`                                                    |

Example create request (after registering or signing in):

```bash
curl -X POST http://localhost:8000/memories \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <access-token>' \
  -d '{"title":"Project note","content":"Remember this exactly.","category":"work","is_favorite":false}'
```

Register example:

```bash
curl -X POST http://localhost:8000/auth/register \
  -H 'Content-Type: application/json' \
  -d '{"email":"you@example.com","password":"a-long-unique-passphrase"}'
```

List/search example: `GET /memories?query=project&category=work&is_favorite=false`. Search is a deterministic case-insensitive text match across title and content; results are ordered by newest creation time, then stable ID. Unknown and non-owned IDs return the same `404` response.

### Semantic search

`POST /memories/search` requires the same bearer authentication as other memory routes. The user ID comes from the authenticated token and is applied in the database query before ranking and limiting; callers cannot choose a user. Query text must be nonblank and at most 2000 characters. `limit` is an integer from 1 to 100 (default 10). Each user can make 20 query-embedding requests per 60-second window by default. The window starts with the first accepted request; subsequent accepted requests do not move its start, and it resets after the configured duration. Configure the count with `AURA_QUERY_EMBEDDING_RATE_LIMIT_PER_MINUTE` (1–1000) and the duration with `AURA_QUERY_EMBEDDING_RATE_LIMIT_WINDOW_SECONDS` (1–86400). This rate limit uses separate query-embedding usage tracking and does not consume or change the chat rate limit. When exceeded, semantic search returns HTTP 429 with a positive `Retry-After` header in seconds. The optional `category` uses the effective enrichment category; every requested tag must match, and any requested entity name may match. `min_importance` is an integer from 1 to 5. Unknown request fields are rejected. Tags use the enrichment correction normalization rules; entity names are trimmed and must be nonblank and at most 100 characters.

Example request:

```bash
curl -X POST http://localhost:8000/memories/search \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <access-token>' \
  -d '{"query":"What did I decide about the Aura database?","limit":5,"category":"work","tags":["aura"],"entities":["Aura"],"min_importance":2}'
```

The response is an array. Each result contains the original memory `id`, `title`, and `content`, selected indexed `metadata`, and a `similarity` score calculated as `1 - cosine_distance` (larger is closer; scores are not calibrated probabilities). Results are ordered by cosine distance ascending, then memory ID ascending for deterministic ties. A request with no matching current vectors returns `[]`.

Example response:

```json
[
  {
    "id": "f0c5a18d-40e1-4a29-9bd4-16c986d7e61e",
    "title": "Aura database decision",
    "content": "Use PostgreSQL with pgvector for semantic retrieval.",
    "metadata": {
      "memory_category": "work",
      "category": "work",
      "memory_type": "decision",
      "tags": ["aura"],
      "entities": [{ "name": "Aura", "entity_type": "other" }],
      "importance": 4,
      "is_favorite": false
    },
    "similarity": 0.82
  }
]
```

The response metadata fields are `memory_category`, effective `category`, `memory_type`, `tags`, `entities`, `importance`, and `is_favorite`; missing list metadata is returned as an empty list and nullable metadata as `null`. `422` represents request validation errors, `401` unauthenticated access, `502` an embedding-provider failure, and `503` missing embedding configuration. API middleware also returns `X-Request-ID` for troubleshooting. The route does not expose the provider request, source fingerprint, vector, or another user's data.

This endpoint performs semantic vector search through the configured embedding provider and PostgreSQL exact cosine retrieval. It is distinct from `GET /memories?query=...`, which performs deterministic case-insensitive keyword matching over title and content. The web UI does not currently expose semantic search. See [architecture](../../docs/architecture.md), [database schema](../../docs/database.md), and [operations](../../docs/operations.md) for system boundaries, storage, and worker operations.

## Memory enrichment worker

Apply migrations before starting the API so the enrichment status and lease columns are
available:

```bash
cd apps/api
uv run alembic upgrade head
uv run uvicorn app.main:app --reload --port 8000
```

The polling worker starts automatically in the FastAPI lifespan; it does not need a
separate command. It polls `memory_enrichments` every second for pending jobs, due
retries, and expired processing leases. Each API process may run a worker because the
database claim is atomic. A job has at most three application-level attempts, with
jittered delays around 5 seconds and 30 seconds. The OpenAI request timeout is 40
seconds, and SDK-level automatic retries are disabled so the persisted attempt count
remains the retry limit. Refusals and invalid enrichment output fail without retry;
transient provider and network errors can be retried.

Each atomic worker claim creates a row in `memory_enrichment_attempts`. The row is
updated with the Responses API response/request IDs, returned model, status, token
usage and outcome when available. Refused, incomplete and invalid responses retain
reported usage. Provider failures without usage keep token and cost fields null. A
worker crash can leave an attempt as `unknown`; recovery never overwrites that row,
and a retry receives a separate record. Usage rows contain no memory text and remain
for billing aggregates after memory deletion, with their memory reference cleared.

Estimated cost is calculated with Decimal arithmetic from the returned model and
deployment configuration. `OPENAI_MODEL_PRICING` is a JSON object keyed by model;
each value has `input_per_million` and `output_per_million`, and may specify
`cached_input_per_million` and `cache_write_input_per_million`. Values are decimal
USD rates. `OPENAI_PRICING_VERSION` labels the configuration snapshot. The applied
rates and version are copied to each attempt for historical explanation. Configure
rates from the organization's approved price source, keyed by the exact returned
Responses API model name; this repository intentionally does not set provider prices.
Missing models, missing rates for reported cached
tokens, or invalid/missing usage produce a null estimate without failing enrichment.
These are estimates based on usage, not actual billed amounts. No usage reporting API
or frontend display is added by this task.

New memories and content edits queue enrichment without changing the original content.
Use `GET /memories/{memory_id}/enrichment` to read `pending`, `processing`,
`completed`, or `failed`, along with `attempt_count`, `last_error`, and
`next_retry_at`, plus the effective enrichment metadata and `manual_fields`.
Authenticated clients can use `PATCH /memories/{memory_id}/enrichment` to correct
summary, category, memory type, tags, entities, and importance. These corrections are
stored separately from AI-generated values and remain effective across retries and
content-triggered re-enrichment until cleared with `clear_overrides`. A `null` scalar
is an explicit manual clear; empty tag/entity arrays clear those values. To return a
field to its AI-generated value, name it in `clear_overrides`. Corrections never
change the original memory content. Existing enrichment rows are migrated as
completed.

### Memory embedding input and lifecycle

Memory embeddings use the versioned `memory-v1` source format. The canonical source
is a compact UTF-8 JSON array of ordered field pairs: format, normalized title,
normalized original content, and (when available) the effective summary. Text is
normalized to Unicode NFC, CRLF/CR line endings become LF, and only outer whitespace
is trimmed. The rendered provider input uses the same fixed field order and labels.
The SHA-256 fingerprint is calculated from the canonical JSON, not the rendered text.

Enrichment in `pending` or `failed` state does not block indexing: the title and
original content are indexed, with an effective user summary included immediately
when present. A completed enrichment contributes its effective summary. Summary
changes can enqueue a new embedding; category, tags, entities, memory type,
importance, favorite state, and owner are stored as structured metadata and do not
cause an embedding provider call by themselves. Provider, model, and dimensions
identify the vector space independently of the source fingerprint.

Embedding jobs and the last successful vector are stored in `memory_embeddings`,
separate from memory content and enrichment records. A claim token, lease, and source
fingerprint are checked before saving results. Changed inputs invalidate the claim;
the old successful vector remains stored until a newer result is accepted. The API
worker synchronizes existing memories at startup to backfill missing inputs and
refresh them after source-format or provider changes.

### Embedding usage audit and pricing

Each embedding worker claim creates a metadata-only `memory_embedding_attempts` row.
It records requested and returned model, provider, dimensions, source fingerprint and
input version, reported input/total tokens, request ID, provider outcome, and indexing
outcome. It never stores source text, vectors, API keys, or provider response bodies.
Audit rows are retained when a memory is deleted; the nullable memory reference is set
to null. Provider success is recorded before vector indexing is completed, so a stale
or failed indexing result does not erase known provider usage. A worker crash before
response metadata is saved is recorded as unknown after lease expiry; token counts and
cost remain null in that case.

Embedding estimates use a separate, versioned input-token rate configuration:

```dotenv
OPENAI_EMBEDDING_PRICING_VERSION=unconfigured
OPENAI_EMBEDDING_MODEL_PRICING={}
```

These are the actual defaults. Set an approved pricing version and exact model-to-rate map only when approved rates are available; otherwise cost remains unknown. Estimates use `Decimal` and are
snapshotted with the applied rate and configuration version. Missing token usage or
price coverage produces a null estimate, not zero. Local sentence-transformer runs
are audited with null token/cost values. `actual_billed_cost` is separate and remains
null because billing reconciliation is not implemented. These records are distinct
from Phase 2 enrichment usage and pricing.

### Resumable embedding backfill

Run the enqueue-only backfill from the repository root. `--directory apps/api`
ensures the API's `.env` file is loaded; configure provider, model, and dimensions
to match the API workers:

```powershell
$env:EMBEDDING_PROVIDER = "openai"
$env:OPENAI_EMBEDDING_MODEL = "text-embedding-3-small"
$env:OPENAI_EMBEDDING_DIMENSIONS = "1536"
uv run --directory apps/api --project . python -m app.commands.embedding_backfill --dry-run
uv run --directory apps/api --project . python -m app.commands.embedding_backfill --batch-size 100
```

The default batch size is 100 memories per transaction; accepted values are 1 to 1000. The command captures a high-water memory ID at startup and pages by ordered
memory ID. Each batch commits independently. It reports scanned rows, candidates,
newly queued work, already-current vectors, existing queued work, terminal failures,
per-memory errors, and the last processed and resume cursors. A run with per-memory
errors exits nonzero after safely processing other records.

Dry-run performs candidate inspection in read-only transactions on PostgreSQL. It
does not enqueue jobs, change embedding rows, or initialize/call an embedding
provider. Use the reported `resume_after_id` to continue after interruption:

```powershell
uv run --directory apps/api --project . python -m app.commands.embedding_backfill `
  --batch-size 100 --after-id <resume_after_id>
```

`--after-id` is an exclusive UUID cursor. When a batch contains per-memory errors,
the resume cursor points before that batch so it will be retried; successful rows in
that batch are safe to revisit. Repeated runs are idempotent. The configured
provider/model/dimensions determine the strategy identity; configure API workers
with the same target strategy before running the backfill. Changing model or
dimensions creates a separate strategy row and retains the previous vector until a
replacement succeeds.

Terminal failures are counted and left unchanged by default. Add `--retry-failed`
to explicitly requeue terminal failures for the configured strategy; the previous
successful vector and its indexed fingerprint are retained. Retryable failures with
a scheduled retry remain owned by the existing worker retry schedule.

The command only enqueues work. The existing background worker makes provider
calls, applies retries, and persists vectors asynchronously. `--batch-size` limits
database work per transaction. Set `AURA_EMBEDDING_WORKER_CONCURRENCY` to control
the number of embedding jobs processed concurrently by each API process (1–10,
default 2). Total concurrency scales with the number of API processes.

## Python checks

Run from `apps/api/`:

```bash
uv run pytest
uv run ruff check app tests migrations
uv run ruff format --check app tests migrations
uv run alembic upgrade head
```

## Integration and regression tests

The normal API suite uses isolated SQLite databases and does not need the local
development database. The PostgreSQL integration suite contains 13 migration,
query-embedding, worker concurrency, and semantic-search tests. Set
`AURA62_POSTGRES_TEST_URL` to a disposable PostgreSQL database whose name ends in
`_aura62_test`. Never point it at a development or production database. The database
must have pgvector available, and the test role must be able to create schemas and
extensions. Install the extension in `public`:

```sql
CREATE EXTENSION IF NOT EXISTS vector WITH SCHEMA public;
```

The integration fixture creates and removes a unique schema for each test. It uses
`public` only as the pgvector fallback, so `public` must not contain application
tables or `alembic_version`. The tests manage their own isolated Alembic revisions;
do not run the ordinary application `alembic upgrade head` against the test
database's `public` schema.

```powershell
$env:AURA62_POSTGRES_TEST_URL = "postgresql+psycopg://<user>:<password>@<host>:5432/aura_aura62_test"
uv run pytest -v tests/test_postgres_enrichment_contract.py
uv run pytest --ignore=tests/test_postgres_enrichment_contract.py
```

CI provisions PostgreSQL 16 with pgvector and uses the disposable
`aura_aura62_test` database. Its standalone migration check creates
`aura_ci_migrations` and runs Alembic with the search path
`aura_ci_migrations,public`; application tables and `alembic_version` are created
there, while the pgvector extension stays in `public`. The mandatory PostgreSQL
integration step then runs the per-test schema suite. CI sets `CI=true`, so missing
`AURA62_POSTGRES_TEST_URL` fails the fixture instead of skipping it. General API
regression tests leave `TEST_DATABASE_URL` unset and continue to use isolated SQLite
fixtures. Provider calls use fakes and do not require OpenAI credentials.

Semantic search request example:

```bash
curl -X POST http://localhost:8000/memories/search \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <access-token>' \
  -d '{"query":"database migration decisions","limit":10,"category":"work","tags":["postgresql"],"entities":["PostgreSQL"],"min_importance":3}'
```

## Semantic retrieval quality evaluation

The version-controlled synthetic corpus is `evaluation/semantic_retrieval/v1.json`. Its `semantic-retrieval-v1` dataset uses stable IDs and relevance grades: 0 = not relevant, 1 = related but not an answer, 2 = useful partial support, and 3 = direct complete answer. It spans synthetic software, environmental monitoring, food science, records, logistics, gardening, equipment, and library examples. Query judgments cover exact matches, paraphrases, related concepts, ambiguous requests, and negatives. Bump the dataset version when memories, queries, judgments, or rubric change; do not silently rewrite an existing version.

The evaluator reports Recall@3/5/10, MRR@3/5/10, and graded nDCG@3/5/10. Positive queries are macro-averaged overall and by query kind; negative queries are excluded from those denominators and reported separately with ranked top results and top-1 similarity distributions. Search currently has no score cutoff, so negative queries are diagnostic and are not expected to return an empty list.

The compared input strategies are current `memory-v1` (title + original content + effective summary), `title-content-v1` (summary ablation), and `title-summary-v1`. These are evaluation-only renderers; they do not alter production indexing or search behavior. The current production query embeds the user query once, then the exact PostgreSQL repository ranks vectors with cosine similarity and stable ID tie-breaking.

After the frozen vector artifact is present, reproduce the offline report without provider calls:

```powershell
cd apps/api
uv run python -m app.evaluation.semantic_retrieval
```

Generate vectors and a measured baseline explicitly with the configured OpenAI provider. This makes live API calls and may incur provider charges; it refuses to replace existing artifacts unless `--overwrite` is supplied:

```powershell
cd apps/api
uv run python -m app.evaluation.semantic_retrieval `
  --refresh-vectors `
  --vectors evaluation/semantic_retrieval/vectors-v1.json `
  --report evaluation/semantic_retrieval/baseline-v1.json
```

The vector artifact records dataset version/checksum, input strategies, provider, model, dimensions, generation time, and code revision. The report records the vector artifact checksum and metric results. Keep these artifacts under version control so normal CI uses frozen synthetic vectors only. Review a new baseline before replacing the prior one; `--overwrite` is explicit for both outputs.

The candidate absolute floors (Recall@5 ≥ 0.85, MRR@5 ≥ 0.75, nDCG@5 ≥ 0.80) and maximum 0.05 aggregate regression are provisional recommendations, not enforced gates. Review measured results before adopting any gate. Synthetic data is small and subjective, model aliases can drift, and these scores are not a substitute for evaluation on a broader consented dataset. Refreshing vectors performs provider calls; metric and frozen-vector tests do not.

## AURA-78 vector search benchmark

The benchmark tooling is isolated from production retrieval and uses only deterministic synthetic 1536-dimensional vectors. It does not call OpenAI. It captures exact results before creating ANN indexes, then compares HNSW and IVFFlat against that frozen ground truth. The simplified sweep has five modes: exact, two HNSW settings, and two IVFFlat settings. Four filter cases cover unfiltered search, category, category plus tags, and a query scoped to a small tenant. It records filtered Recall@10, undefined recall when exact results are empty, underfill, selectivity, latency percentiles, throughput, index-use validity, index build/size, vector insert/update timings, and `EXPLAIN (ANALYZE, BUFFERS, SETTINGS, FORMAT JSON)` plans. A configuration is marked invalid if its intended index is absent from any captured plan. JSON and Markdown reports are written to `benchmark-results/aura78/`.

The runner requires an already provisioned PostgreSQL 18 database with pgvector 0.8.7 installed. Set only `AURA78_BENCHMARK_DATABASE_URL` to the dedicated disposable database named exactly `aura_aura78_bench`, on `localhost`, `127.0.0.1`, or `::1`, with no URL query options. The URL port must equal `AURA78_BENCHMARK_PORT`; that setting defaults to `5432` and can select an alternate unprivileged port when the default is occupied. It resolves the approved host, rejects any non-loopback resolution, and pins the connection to a resolved loopback IP. It also checks `current_database()` before creating anything. It creates a uniquely named `aura78_<uuid>` schema and drops only that schema on completion; it never creates or drops the extension or touches application tables. Do not point it at `DATABASE_URL` or a development/production database.

Run the default 10K and 100K suites only after provisioning and approving the dedicated benchmark database:

```powershell
$env:AURA78_BENCHMARK_DATABASE_URL = "postgresql+psycopg://user:password@localhost:5432/aura_aura78_bench"
uv run python -m app.commands.aura78_vector_benchmark
```

The simplified 10K run uses exact, HNSW (`16/64/40` and `16/64/100`), and IVFFlat (`5/2` and `10/8`) configurations, with query concurrency `1` and `4` by default. The benchmark scenarios are unfiltered, category, category plus tags, and a small-tenant query.

If port 5432 is occupied, configure a different loopback port consistently in both settings. For example, if a separate benchmark container publishes PostgreSQL on host port 55433:

```powershell
$env:AURA78_BENCHMARK_PORT = "55433"
$env:AURA78_BENCHMARK_DATABASE_URL = "postgresql+psycopg://user:password@127.0.0.1:55433/aura_aura78_bench"
uv run python -m app.commands.aura78_vector_benchmark
```

The 500K case is intentionally gated. Verify available RAM, free disk, PostgreSQL capacity and the disposable database first, then explicitly enable it:

```powershell
uv run python -m app.commands.aura78_vector_benchmark --sizes 10000 100000 500000 --allow-high-volume
```

The optional 1M case is disabled unless requested explicitly with both `--include-million` and `--allow-high-volume`. High-volume cases were not run as part of implementation verification. A successful run reports measured values only; it does not apply proposed acceptance thresholds or modify production search behavior.

The default index sweep uses two HNSW configurations (`m=16`, `ef_construction=64`, `ef_search=40/100`) and two row-count-derived IVFFlat configurations. Custom sweeps can be supplied with repeatable `--hnsw-config M EF_CONSTRUCTION EF_SEARCH` and `--ivfflat-config LISTS PROBES` options, with at most four per family. Each configuration has a unique identity. Example: `--hnsw-config 16 64 40 --hnsw-config 24 100 100 --ivfflat-config 10 4 --ivfflat-config 20 8`.

Set `--dataset-seed` and `--query-seed` independently to reproduce a dataset and its query vectors; both values are recorded in JSON and Markdown reports. The legacy `--seed` option remains an alias for `--dataset-seed`. Reports also include the Git revision and whether the working tree was modified when available.

Reports label client platform/CPU separately from PostgreSQL-server resources. Server CPU, memory, and free disk are marked unavailable when they cannot be queried; client values are never presented as server values. Query warmup samples are timed separately and excluded from latency percentiles. Initial load and index build execution and transaction commit durations are reported separately. Write samples report insert execution and commit separately; vector updates report backup, update execution, restore, and commit separately. The report contains measured values only; no estimates are mixed into benchmark measurements. Exact baseline plans show ANN index use as not applicable; HNSW and IVFFlat configurations are valid only when the intended index appears in every captured plan.

Each run writes uniquely named JSON and Markdown reports with `completed`, `failed`, or `interrupted` status. When a stage fails, the incomplete report retains completed configurations, per-query samples and other measurements collected so far, the active stage/configuration, a redacted error description, and schema cleanup outcome. Ctrl+C is recorded as an interrupted run where the process can complete cleanup and report writing. A report writing failure is raised to the caller; the runner makes a separate best-effort failed report and does not replace an existing report.
