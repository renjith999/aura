# Aura

Aura is an AI unified recall assistant: a private place to collect, search, and retrieve the context that matters to you.

## Backend direction

The supported backend is Python + FastAPI in `apps/api/app`. The TypeScript/Fastify bootstrap in `apps/api/src` is legacy code from the earlier Phase 0 baseline. It is retained for reference and is not a supported runtime or startup path.

## Repository layout

```text
apps/
  api/app/          Python + FastAPI backend (authoritative)
  api/src/          Legacy TypeScript/Fastify code (reference only)
  web/              React + Vite client shell
packages/
  contracts/        Shared TypeScript contracts used by the web workspace
```

## Prerequisites

- Python 3.13
- uv
- PostgreSQL 16 or newer with the pgvector extension available (required by the embedding migrations)
- Node.js 22 or newer and pnpm 9 (`corepack enable` is recommended)

## Quick start

1. Copy `apps/api/.env.example` to `apps/api/.env` and set any local values you need.
2. Install Python dependencies: `uv sync --project apps/api --group dev`.
3. Start a local PostgreSQL 16 database with pgvector available. The included Compose service uses the plain `postgres:16-alpine` image and does not install pgvector; do not use it for the embedding migrations as-is. One reproducible alternative is the [pgvector PostgreSQL Docker image](https://github.com/pgvector/pgvector): `docker run --name aura-pgvector -e POSTGRES_DB=aura -e POSTGRES_USER=aura -e POSTGRES_PASSWORD=aura -p 5432:5432 -v aura-pgvector-data:/var/lib/postgresql/data -d pgvector/pgvector:pg16`. This uses the local example credentials and creates a dedicated persistent volume; if port 5432 is occupied, choose another host port and update `DATABASE_URL`. Ensure the migration role can run `CREATE EXTENSION IF NOT EXISTS vector`, then apply the schema from `apps/api/` with `uv run alembic upgrade head`.
4. Install JavaScript workspace dependencies: `pnpm install`.
5. Start the supported API and web development servers: `pnpm dev`.

The FastAPI service runs at `http://localhost:8000`. Its health endpoint is `http://localhost:8000/health`, and Swagger UI is at `http://localhost:8000/docs`. To start only one app, run `pnpm --filter @aura/api dev` or `pnpm --filter @aura/web dev`.

## Useful commands

| Command                                                    | Purpose                                              |
| ---------------------------------------------------------- | ---------------------------------------------------- |
| `pnpm dev`                                                 | Run the FastAPI backend and web client in watch mode |
| `pnpm --filter @aura/api dev`                              | Run only the FastAPI backend                         |
| `pnpm --filter @aura/web dev`                              | Run only the web client                              |
| From `apps/api/`: `uv run pytest`                          | Run Python tests                                     |
| From `apps/api/`: `uv run ruff check app tests migrations` | Lint the active API and its tests                    |
| `pnpm build`                                               | Build JavaScript workspaces                          |
| `pnpm lint`                                                | Lint JavaScript workspaces                           |

See the [API guide](apps/api/README.md) for endpoint examples, authentication, error responses, and configuration; [the architecture guide](docs/architecture.md) for system boundaries and lifecycle diagrams; [the database reference](docs/database.md) for tables and migrations; [the operations guide](docs/operations.md) for runtime setup and worker behavior; [ADR 0001](docs/adr/0001-durable-enrichment-and-audit.md) for enrichment design decisions; and [the contribution guide](CONTRIBUTING.md) for repository conventions.
