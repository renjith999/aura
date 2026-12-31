# Aura operations and configuration

This guide describes the supported Python/FastAPI runtime. The TypeScript/Fastify code in `apps/api/src` is legacy and is not a deployment target. Production must use PostgreSQL; Redis is included in local Compose but is not currently used by the application.

## Local development

Requirements: Python 3.13, `uv`, Node.js 22+, pnpm 9, and PostgreSQL 16+ with pgvector installed. The repository's Compose PostgreSQL service uses a plain PostgreSQL image and does not include pgvector. Before applying migrations, provision a PostgreSQL server/image with a compatible pgvector extension and ensure the migration role may run `CREATE EXTENSION IF NOT EXISTS vector`. Do not change the Compose service implicitly; its image and runtime behavior are unchanged by this guide. From the repository root, after configuring a pgvector-enabled database:

```bash
cp apps/api/.env.example apps/api/.env
docker run --name aura-pgvector -e POSTGRES_DB=aura -e POSTGRES_USER=aura -e POSTGRES_PASSWORD=aura -p 5432:5432 -v aura-pgvector-data:/var/lib/postgresql/data -d pgvector/pgvector:pg16
uv sync --project apps/api --group dev
uv run --project apps/api alembic upgrade head
pnpm install
pnpm dev
```

The API defaults to `http://localhost:8000`; Vite defaults to `http://localhost:5173`. To run the API alone, from `apps/api/` use `uv run uvicorn app.main:app --reload --port 8000`. FastAPI lifespan startup starts separate enrichment and embedding polling workers; shutdown cancels both. There is no separate worker command. Stop with Ctrl+C.

Apply Alembic migrations before starting the service. The example `DATABASE_URL` matches the local example PostgreSQL credentials. The Compose PostgreSQL service remains unchanged and is not pgvector-enabled. Never copy production secrets into tracked files; `apps/api/.env` and `apps/web/.env.local` are local-only configuration.

## Environment settings

Settings load from environment variables or `apps/api/.env`; environment variables take precedence. See `apps/api/.env.example` for the full template and defaults.

| Variable                            | Default                                  | Runtime behavior                                                                                                                                                     |
| ----------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ENVIRONMENT`                       | `development`                            | `development`, `test`, or `production`; production requires an explicit non-SQLite `DATABASE_URL`.                                                                   |
| `DATABASE_URL`                      | Local PostgreSQL URL                     | SQLAlchemy URL. Keep credentials in a secret store for hosted deployments.                                                                                           |
| `OPENAI_API_KEY`                    | Empty                                    | Optional for process startup; required for `/chat`, OpenAI enrichment, and OpenAI embeddings used by indexing and semantic search. Stored as a redacted `SecretStr`. |
| `EMBEDDING_PROVIDER`                | `openai`                                 | `openai` or `sentence-transformers`; selects the background indexing and semantic-query provider.                                                                    |
| `OPENAI_EMBEDDING_MODEL`            | `text-embedding-3-small`                 | Requested OpenAI embedding model.                                                                                                                                    |
| `OPENAI_EMBEDDING_DIMENSIONS`       | `1536`                                   | Expected vector dimensions for the OpenAI strategy.                                                                                                                  |
| `SENTENCE_TRANSFORMERS_MODEL`       | `sentence-transformers/all-MiniLM-L6-v2` | Optional local model name.                                                                                                                                           |
| `SENTENCE_TRANSFORMERS_DIMENSIONS`  | `384`                                    | Required configured output dimensions for the selected local strategy.                                                                                               |
| `AURA_EMBEDDING_WORKER_CONCURRENCY` | `2`                                      | Embedding jobs processed concurrently per API process; range 1–10.                                                                                                   |
| `OPENAI_PRICING_VERSION`            | `unconfigured`                           | Label copied into each claimed enrichment attempt.                                                                                                                   |
| `OPENAI_MODEL_PRICING`              | `{}`                                     | JSON object keyed by the exact model name returned by the Responses API. Missing rates make cost estimates unavailable without blocking enrichment.                  |
| `OPENAI_EMBEDDING_PRICING_VERSION`  | `unconfigured`                           | Separate embedding pricing label snapshotted per attempt.                                                                                                            |
| `OPENAI_EMBEDDING_MODEL_PRICING`    | `{}`                                     | JSON model map with `input_per_million`; missing rates leave embedding estimated cost null.                                                                          |
| `WEB_ORIGIN`                        | `http://localhost:5173`                  | Single allowed browser origin for CORS.                                                                                                                              |
| `API_PORT`                          | `8000`                                   | Documented application port; local uvicorn command passes its port explicitly.                                                                                       |
| `LOG_LEVEL`                         | `INFO`                                   | Standard Python logging level accepted by settings.                                                                                                                  |
| `ACCESS_TOKEN_TTL_SECONDS`          | `86400`                                  | Bearer-token lifetime, from 1 through 2,592,000 seconds.                                                                                                             |
| `CHAT_RATE_LIMIT_PER_MINUTE`        | `10`                                     | Maximum per-user requests per configured window (the name is historical; the value is the count).                                                                    |
| `CHAT_RATE_LIMIT_WINDOW_SECONDS`    | `60`                                     | Chat usage window duration in seconds.                                                                                                                               |
| `AURA_QUERY_EMBEDDING_RATE_LIMIT_PER_MINUTE` | `20`                            | Per-user semantic-search requests per window; valid range 1–1000. Primary environment variable; Settings alias: `query_embedding_rate_limit_per_minute`.             |
| `AURA_QUERY_EMBEDDING_RATE_LIMIT_WINDOW_SECONDS` | `60`                         | Query-embedding window duration in seconds; valid range 1–86400. Primary environment variable; Settings alias: `query_embedding_rate_limit_window_seconds`.          |
| `CHAT_MAX_INPUT_CHARACTERS`         | `4000`                                   | Maximum chat message length.                                                                                                                                         |
| `CHAT_MAX_OUTPUT_TOKENS`            | `1000`                                   | Maximum output tokens requested for chat completions.                                                                                                                |
| `VITE_API_URL`                      | `http://localhost:8000`                  | Frontend API origin; defined in `apps/web/.env.example`.                                                                                                             |

The uppercase query-embedding names are the documented environment variables. The matching lower-case names are also accepted by `Settings` as alternate setting names.

`OPENAI_API_KEY` and `DATABASE_URL` use secret types in application settings. Do not place secrets in logs, issue examples, or committed configuration. Production deployment packaging, secret rotation, and a dedicated worker deployment are not defined in this repository.

For local embeddings, install `uv sync --project apps/api --extra local-embeddings`, set `EMBEDDING_PROVIDER=sentence-transformers`, and ensure the configured dimensions match the returned model vector. Local mode does not require the OpenAI embedding API. The embedding worker and search service use the same selected strategy identity.

`OPENAI_API_KEY` is required for successful provider-backed memory enrichment. The enrichment service does not preflight whether it is configured and does not return a configuration-specific `503`; provider failures flow through the existing enrichment failure lifecycle and are reflected in the persisted enrichment status and attempt history.

Semantic search has an independent per-user query-embedding rate limit. It defaults to 20 requests per 60-second window. The window starts with the first accepted request; subsequent accepted requests do not move its start, and it resets after the configured duration. Configure it with `AURA_QUERY_EMBEDDING_RATE_LIMIT_PER_MINUTE` (1–1000) and `AURA_QUERY_EMBEDDING_RATE_LIMIT_WINDOW_SECONDS` (1–86400). Exceeding the limit returns HTTP 429 with a positive `Retry-After` header in seconds. These settings do not change or consume the separate chat rate limit.

## Pricing configuration

Pricing is supplied by deployment configuration rather than hardcoded provider rates. Both enrichment and embedding rates are configured separately and keyed by the exact model returned by the provider. Defaults leave estimates unconfigured:

```dotenv
OPENAI_PRICING_VERSION=unconfigured
OPENAI_MODEL_PRICING={}
OPENAI_EMBEDDING_PRICING_VERSION=unconfigured
OPENAI_EMBEDDING_MODEL_PRICING={}
```

Configure only approved current rates. Embedding pricing uses an `input_per_million` decimal rate; enrichment uses its separate input/output and optional cache rate fields. Missing usage, a missing rate, or an unconfigured pricing version leaves the estimate null. Rates and version are snapshotted on each attempt so later configuration changes do not alter history. The application distinguishes estimated cost from actual billed cost; actual billing reconciliation is not implemented.

## Worker behavior and recovery

Each API process starts a database polling coroutine in its FastAPI lifespan. It sleeps one second between iterations, marks expired final-attempt leases failed, and claims one eligible row at a time. Memory creation and content changes also enqueue a one-shot FastAPI background task; the database claim prevents it from duplicating the poller's work. No Redis queue or in-memory-only job registry is used.

The states are `pending`, `processing`, `completed`, and `failed`. Jobs have at most three application attempts. Incomplete responses and retryable provider/network failures can retry at approximately 5 and 30 seconds with ±20% jitter; refusal and validation failures terminate. The Responses API request timeout is 40 seconds; leases last 90 seconds. OpenAI SDK automatic retries are disabled.

If a worker exits while processing, the lease makes the job eligible for recovery after expiration. When attempts remain, another claim marks the previous still-started attempt as `unknown` and creates a distinct attempt row. If the final lease expires, the generation becomes failed with `worker_lease_expired`; there is no fourth application attempt. The original memory content is checked against its SHA-256 source hash before and after provider work. Stale output is discarded, but any available provider usage remains recorded.

Monitor API availability with `GET /health`, inspect request IDs with the `X-Request-ID` response header, and inspect enrichment state via the authenticated `GET /memories/{memory_id}/enrichment` endpoint. The endpoint exposes status and retry timing, not attempt-level token/cost history. There is no administrative usage report, worker-specific health endpoint, or separate worker process in the current application.

```mermaid
flowchart TD
    Claim[Atomic claim and persist attempt] --> Call[Responses API request, 40s timeout]
    Call -->|Valid output; source hash matches| Done[completed]
    Call -->|Incomplete or transient error| Retry{Attempts remain?}
    Retry -->|Yes: about 5s then 30s, jittered| Due[failed with next_retry_at]
    Due --> Claim
    Retry -->|No| Failed[failed, no next retry]
    Call -->|Refusal or validation error| Failed
    Claim -->|90s processing lease expires| Lease{Attempts remain?}
    Lease -->|Yes| Recovery[reclaim; prior started attempt becomes unknown]
    Recovery --> Claim
    Lease -->|No| Expired[failed: worker_lease_expired]
```

## Security, CORS, and logs

Bearer tokens are random opaque values; only their SHA-256 hashes are stored. Passwords are PBKDF2-SHA256 hashes. Memory operations and chat require authentication. Keep the API behind HTTPS and an appropriately configured trusted ingress in hosted environments; the repository does not provide a production reverse-proxy or deployment manifest.

CORS allows the configured `WEB_ORIGIN`, credentials are disabled, and methods are limited to `GET`, `POST`, `PATCH`, and `DELETE`. API middleware logs request ID, method, path, status, and duration, and returns `X-Request-ID`. Unexpected errors log the exception type rather than exception text. Request bodies, query strings, bearer credentials, and memory text are excluded from request logs.

## Operational checks

From `apps/api/`:

```bash
uv run alembic current
uv run alembic upgrade head
uv run pytest
uv run ruff check app tests migrations
uv run ruff format --check app tests migrations
```

PostgreSQL integration tests use a dedicated disposable database configured with
`AURA62_POSTGRES_TEST_URL`; the database name must end in `_aura62_test`. Tests create
and drop random schemas there. Locally, the suite skips when the variable is unset;
CI treats missing configuration as a failure and runs the suite as a mandatory
separate step. CI uses PostgreSQL 16 with pgvector. General API tests keep
`TEST_DATABASE_URL` unset and use isolated SQLite fixtures. See the API README for
the local test command and database safety instructions.

In CI, the standalone Alembic head check runs in `aura_ci_migrations` with search
path `aura_ci_migrations,public`; application tables and `alembic_version` stay out
of `public`, which holds the pgvector extension used as a fallback by each
integration test's unique schema. The ordinary `alembic upgrade head` command above
is for the configured application database, not the integration test database.

Embedding attempts are audited in `memory_embedding_attempts`. Configure
`OPENAI_EMBEDDING_PRICING_VERSION` and `OPENAI_EMBEDDING_MODEL_PRICING` only with
approved rates. The model-pricing setting is a JSON object keyed by exact returned
model name, with an `input_per_million` decimal rate. The configuration is separate
from enrichment pricing; rates and version are snapshotted per attempt. Missing token
usage, a missing rate, or an unconfigured pricing version leaves estimated cost
unknown (`null`), never zero. `actual_billed_cost` remains null until a billing
reconciliation source is implemented. Local provider attempts have no fabricated
token usage or provider cost. There is no user-facing usage report. Do not add memory
text, vectors, API keys, or raw provider errors to logs or audit rows.

## Embedding backfill and recovery

The backfill command only scans memories and enqueues missing or outdated work; it
does not call the embedding provider. Run it from the repository root:

```bash
uv run --directory apps/api --project . python -m app.commands.embedding_backfill --dry-run
uv run --directory apps/api --project . python -m app.commands.embedding_backfill --batch-size 100
```

`--batch-size` accepts 1–1000 (default 100). `--after-id <memory-uuid>` resumes
after a memory ID; use the reported `resume_after_id` for a restartable scan.
`--retry-failed` explicitly requeues terminal failures for the configured strategy.
Use `--dry-run` to review candidates without database changes before requeueing
failures. The worker processes queued rows, so keep an API process running after
enqueueing. Re-running the backfill is safe because enqueueing is idempotent; use it
to enqueue missing or outdated vectors for the currently configured strategy.

The poller synchronizes missing/outdated work at startup, then checks for work every
second. It claims jobs with durable database leases and claim tokens; the default
concurrency is two jobs per API process (configurable from 1 to 10). Each claim has a
90-second lease and the application allows at most three attempts, with retry delays
around five and thirty seconds plus or minus 20% jitter. Expired work is reclaimed
while attempts remain; an expired final attempt becomes terminally failed. A new claim
rebuilds current canonical input, and completion checks the source fingerprint and
input version again before replacing the current vector.
Inspect `memory_embeddings` for strategy state and `memory_embedding_attempts` for
provider/indexing outcomes, usage and pricing snapshots. These records are operational
database data; no administrative audit endpoint is currently provided.
