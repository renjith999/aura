# Aura database schema

PostgreSQL is the supported runtime database. SQLAlchemy models are in `apps/api/app/models/`; ordered schema changes are in `apps/api/migrations/versions/`. SQLite-specific test schemas are not the production schema. Apply migrations from `apps/api/` with `uv run alembic upgrade head`.

## Entity relationships

```mermaid
erDiagram
    USERS ||--o{ USER_SESSIONS : owns
    USERS ||--o| CHAT_USAGE_WINDOWS : has
    MEMORIES ||--o| MEMORY_ENRICHMENTS : has
    MEMORIES ||--o| MEMORY_ENRICHMENT_OVERRIDES : has
    MEMORIES o|--o{ MEMORY_ENRICHMENT_ATTEMPTS : referenced_by
    MEMORIES ||--o{ MEMORY_EMBEDDINGS : indexed_as
    MEMORIES o|--o{ MEMORY_EMBEDDING_ATTEMPTS : referenced_by

    USERS {
        string id PK
        string email UK
        string password_hash
        datetime created_at
    }
    USER_SESSIONS {
        string token_hash PK
        string user_id FK
        datetime created_at
        datetime expires_at
    }
    CHAT_USAGE_WINDOWS {
        string user_id PK,FK
        datetime window_started_at
        int request_count
    }
    MEMORIES {
        string id PK
        string title
        text content
        string category
        boolean is_favorite
        string user_id
        datetime created_at
        datetime updated_at
    }
    MEMORY_ENRICHMENTS {
        string memory_id PK,FK
        string generation_id
        string status
        int attempt_count
        string source_content_hash
        string summary
        string category
        string memory_type
        json tags
        json entities
        int importance
    }
    MEMORY_ENRICHMENT_OVERRIDES {
        string memory_id PK,FK
        json overrides
    }
    MEMORY_ENRICHMENT_ATTEMPTS {
        string id PK
        string memory_id FK
        string generation_id
        int attempt_number
        string outcome
        int input_tokens
        int output_tokens
        int total_tokens
        decimal cost_estimate
        string pricing_version
    }
    MEMORY_EMBEDDINGS {
        string memory_id PK,FK
        string provider PK
        string model PK
        int dimensions PK
        string status
        string input_version
        string source_fingerprint
        vector vector
        json desired_metadata_json
        json indexed_metadata_json
        int attempt_count
        datetime lease_expires_at
    }
    MEMORY_EMBEDDING_ATTEMPTS {
        string id PK
        string memory_id FK
        string claim_token UK
        string provider
        string requested_model
        string returned_model
        int dimensions
        string provider_outcome
        string indexing_outcome
        int input_tokens
        int total_tokens
        string request_id
        decimal estimated_cost
        decimal actual_billed_cost
        string pricing_version
    }
```

`MEMORIES.user_id` is indexed but has no database foreign key to `USERS`; ownership isolation is enforced in application queries. User sessions and chat usage windows do use foreign keys to users with `ON DELETE CASCADE`.

## Memory, enrichment, and embedding tables

| Table                         | Purpose                                                                        | Important constraints and deletion behavior                                                                                                                                                                                                                          |
| ----------------------------- | ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `memories`                    | Original title, content, user category, favorite state, and owner ID.          | `id` primary key; `user_id` index. `content` remains user-authored and is not overwritten by enrichment.                                                                                                                                                             |
| `memory_enrichments`          | One current AI generation per memory, including metadata and lifecycle state.  | `memory_id` primary key and FK to memories with `ON DELETE CASCADE`; status check; nonnegative attempt count. Stores a SHA-256 source-content hash, not a copy of the content.                                                                                       |
| `memory_enrichment_overrides` | User-authored overrides keyed by metadata field.                               | One row per memory; FK with `ON DELETE CASCADE`; PostgreSQL JSONB. Empty override objects are removed by repository logic.                                                                                                                                           |
| `memory_enrichment_attempts`  | Append-style record for each worker claim/provider attempt.                    | Unique `(generation_id, attempt_number)`; positive attempt number; constrained outcomes and nonnegative token counts. Nullable memory FK uses `ON DELETE SET NULL`, retaining cost/usage history after memory deletion. Indexed on `memory_id` and `generation_id`.  |
| `memory_embeddings`           | Per-memory durable indexing state and last successful vector for one strategy. | Composite primary key `(memory_id, provider, model, dimensions)`; memory FK uses `ON DELETE CASCADE`; status, dimensions, fingerprint and current-vector consistency checks; partial queue/lease indexes. Vector is PostgreSQL `vector` and is `NULL` until indexed. |
| `memory_embedding_attempts`   | Metadata-only audit of each worker claim/provider attempt.                     | Unique claim token; separate provider and indexing outcomes; nullable memory FK uses `ON DELETE SET NULL`; nonnegative usage/cost checks and request-ID index. It contains no source text or vector.                                                                 |

`MemoryEnrichment` contains `generation_id`, generation and prompt versions, model, status, attempt count, last error code, next retry time, lease expiration, completion time, and structured enrichment metadata. Tags and entities use JSONB in PostgreSQL (JSON in SQLite tests). The current enrichment row is refreshed for a new memory-content generation, while attempt audit rows retain prior generation and pricing snapshots. Attempt `generation_id` is intentionally not a foreign key to the one current enrichment row, because historical attempts must remain valid after that row is assigned a later generation.

Attempt rows record requested/returned model, prompt/schema versions, source hash, outcome, provider status, response/request IDs, provider-reported token details, decimal estimated cost, currency, pricing version, applied per-million rates, and start/response/record timestamps. They do not store memory content. Cost is an estimate, not provider invoice data. No usage aggregation/reporting endpoint is currently exposed.

## Migration history

The migration chain starts with memory/auth and chat-usage tables, then adds enrichment (`eddc57be03de`), enrichment retry state (`a58f3b8c1d20`), manual overrides (`b59a14d6e320`), enrichment usage audit (`c6b7e24a901d`), embedding lifecycle (`d73a49c1f208`), native multi-strategy pgvector storage (`4c3f8a1d90be`), and embedding attempt audit (`b7e1c903a421`). The embedding lifecycle migration initially created JSONB vector storage; the forward native-strategy migration enables the PostgreSQL `vector` extension, converts legacy vectors, and permits separate strategy rows. The audit migration adds metadata-only attempt records with independent provider and indexing outcomes.

Before applying the embedding migrations, the PostgreSQL server must have pgvector's extension files installed and the migration role must have permission to execute `CREATE EXTENSION IF NOT EXISTS vector`. The included Compose service is plain `postgres:16-alpine` and does not supply pgvector. Install/use a compatible pgvector-enabled PostgreSQL distribution first; the migration creates the extension in the target database. SQLite tests use a JSON type variant and do not verify native vector DDL or cosine operators. The migration does not remove the shared extension on downgrade.

`memory_embeddings` uses native pgvector storage with the configured dimensions (default OpenAI strategy: 1536; optional local strategy default: 384). The composite key allows provider/model/dimension strategies to coexist for the same memory. Desired source fingerprint/input version are separate from indexed fingerprint/input version; only a completed row whose vector and indexed identity match the desired strategy/source is eligible for search. Queue and lease partial indexes support pending, retryable, and expired work. No production HNSW or IVFFlat index is installed; retrieval currently uses exact cosine distance.

`memory_embedding_attempts` snapshots provider/model/dimension identity, source fingerprint and input version, claim token, attempt number, provider/indexing outcomes, returned model, request ID, token usage, and pricing metadata. It intentionally excludes memory text, vectors, credentials, and raw provider responses. Its nullable `memory_id` uses `ON DELETE SET NULL`, so audit rows survive memory deletion; the strategy row and vector are deleted with the memory through `ON DELETE CASCADE`.

Useful inspection and migration commands, run from `apps/api/`:

```bash
uv run alembic current
uv run alembic history
uv run alembic upgrade head
```

Use the isolated migration test instructions in [the API guide](../apps/api/README.md#integration-and-regression-tests) for disposable PostgreSQL validation; never use a development database for destructive migration tests.

## Integrity and data lifecycle notes

- Enrichment claims use transaction locking and a conditional update; PostgreSQL workers use `FOR UPDATE SKIP LOCKED` to coordinate competing API processes.
- Successful metadata writes require the current memory content hash to equal the generation source hash. Content edits queue a new generation; stale provider output is discarded.
- Manual overrides are separate from AI fields and are overlaid by the response layer. They do not modify `memories.content`.
- Deleting a memory cascades its current enrichment and override rows. Attempt rows remain and their `memory_id` becomes null.
- Deleting a memory also cascades its `memory_embeddings` strategy rows and vectors. `memory_embedding_attempts` rows are retained with `memory_id` set to null.
- Schema checks are defined both by models/migrations and exercised by SQLite and disposable PostgreSQL tests. PostgreSQL-specific tests skip locally if their dedicated test URL is not configured; CI fails if it is missing and runs the suite as a mandatory step. CI's standalone Alembic head check uses `aura_ci_migrations`; integration tests use unique schemas and keep application tables and `alembic_version` out of `public`, which contains the pgvector extension. See the [API guide](../apps/api/README.md#integration-and-regression-tests) for setup details.
