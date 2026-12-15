import importlib.util
from pathlib import Path

from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import create_engine, inspect, text

MIGRATION_PATH = (
    Path(__file__).parents[1]
    / "migrations"
    / "versions"
    / "b7e1c903a421_memory_embedding_attempt_audit.py"
)


def test_embedding_attempt_migration_creates_audit_table_and_downgrades(monkeypatch):
    spec = importlib.util.spec_from_file_location(
        "embedding_attempt_migration", MIGRATION_PATH
    )
    assert spec is not None and spec.loader is not None
    migration = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(migration)
    engine = create_engine("sqlite://")
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE memories (id VARCHAR(36) PRIMARY KEY)"))
        operations = Operations(MigrationContext.configure(connection))
        monkeypatch.setattr(migration, "op", operations)
        migration.upgrade()
        inspector = inspect(connection)
        assert "memory_embedding_attempts" in inspector.get_table_names()
        assert {
            column["name"]
            for column in inspector.get_columns("memory_embedding_attempts")
        } >= {
            "claim_token",
            "provider_outcome",
            "indexing_outcome",
            "input_tokens",
            "total_tokens",
            "estimated_cost",
            "actual_billed_cost",
        }
        migration.downgrade()
        assert "memory_embedding_attempts" not in inspect(connection).get_table_names()
    engine.dispose()
