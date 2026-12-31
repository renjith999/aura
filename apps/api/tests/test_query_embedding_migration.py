import importlib.util
from pathlib import Path

from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import create_engine, inspect, text

MIGRATION_PATH = (
    Path(__file__).parents[1]
    / "migrations"
    / "versions"
    / "f1a2b3c4d5e6_query_embedding_observability.py"
)


def test_query_embedding_migration_upgrade_and_downgrade(monkeypatch):
    spec = importlib.util.spec_from_file_location(
        "query_embedding_migration", MIGRATION_PATH
    )
    assert spec is not None and spec.loader is not None
    migration = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(migration)
    engine = create_engine("sqlite://")
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE users (id VARCHAR(36) PRIMARY KEY)"))
        monkeypatch.setattr(
            migration, "op", Operations(MigrationContext.configure(connection))
        )
        migration.upgrade()
        inspector = inspect(connection)
        assert {"query_embedding_attempts", "query_embedding_usage_windows"} <= set(
            inspector.get_table_names()
        )
        assert {
            index["name"] for index in inspector.get_indexes("query_embedding_attempts")
        } == {
            "ix_query_embedding_attempts_user_id",
            "ix_query_embedding_attempts_request_id",
        }
        migration.downgrade()
        assert not (
            {"query_embedding_attempts", "query_embedding_usage_windows"}
            & set(inspect(connection).get_table_names())
        )
    engine.dispose()
