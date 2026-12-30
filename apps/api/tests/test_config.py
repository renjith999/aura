import pytest
from pydantic import ValidationError

from app.core.config import Settings, settings


def test_app_configuration() -> None:
    assert settings.app_name == "Aura API"
    assert settings.app_version == "0.1.0"
    assert settings.environment == "development"
    assert settings.api_port == 8000
    assert settings.log_level == "INFO"
    assert settings.embedding_worker_concurrency == 2
    assert settings.query_embedding_rate_limit_per_minute == 20
    assert settings.query_embedding_rate_limit_window_seconds == 60


def test_embedding_worker_concurrency_loads_from_environment(monkeypatch) -> None:
    monkeypatch.setenv("AURA_EMBEDDING_WORKER_CONCURRENCY", "7")

    configured = Settings(_env_file=None)

    assert configured.embedding_worker_concurrency == 7


def test_settings_load_values_from_environment(monkeypatch) -> None:
    monkeypatch.setenv("APP_NAME", "Configured Aura")
    monkeypatch.setenv("API_PORT", "8011")
    monkeypatch.setenv("DATABASE_URL", "sqlite:///./configured.db")
    monkeypatch.setenv("LOG_LEVEL", "warning")
    monkeypatch.setenv("OPENAI_PRICING_VERSION", "pricing-test-v1")
    monkeypatch.setenv("OPENAI_EMBEDDING_PRICING_VERSION", "embedding-test-v2")
    monkeypatch.setenv(
        "OPENAI_EMBEDDING_MODEL_PRICING",
        '{"text-embedding-3-small":{"input_per_million":"0.02"}}',
    )
    monkeypatch.setenv(
        "OPENAI_MODEL_PRICING",
        '{"gpt-5-mini":{"input_per_million":"1.25","output_per_million":"4.5"}}',
    )

    configured = Settings(_env_file=None)

    assert configured.app_name == "Configured Aura"
    assert configured.api_port == 8011
    assert configured.database_url.get_secret_value() == "sqlite:///./configured.db"
    assert configured.log_level == "WARNING"
    assert configured.openai_pricing_version == "pricing-test-v1"
    assert str(configured.openai_model_pricing["gpt-5-mini"].input_per_million) == (
        "1.25"
    )
    assert configured.openai_embedding_pricing_version == "embedding-test-v2"
    assert (
        str(
            configured.openai_embedding_model_pricing[
                "text-embedding-3-small"
            ].input_per_million
        )
        == "0.02"
    )


def test_query_embedding_rate_limits_load_from_environment(monkeypatch) -> None:
    monkeypatch.setenv("AURA_QUERY_EMBEDDING_RATE_LIMIT_PER_MINUTE", "25")
    monkeypatch.setenv("AURA_QUERY_EMBEDDING_RATE_LIMIT_WINDOW_SECONDS", "90")
    configured = Settings(_env_file=None)
    assert configured.query_embedding_rate_limit_per_minute == 25
    assert configured.query_embedding_rate_limit_window_seconds == 90


@pytest.mark.parametrize(
    "values",
    [
        {"api_port": 0},
        {"api_port": 65536},
        {"web_origin": "localhost:5173"},
        {"web_origin": "http://localhost:99999"},
        {"database_url": "this is not a database url"},
        {"embedding_worker_concurrency": 0},
        {"embedding_worker_concurrency": 11},
        {"query_embedding_rate_limit_per_minute": 0},
        {"query_embedding_rate_limit_per_minute": 1001},
        {"query_embedding_rate_limit_window_seconds": 0},
        {"query_embedding_rate_limit_window_seconds": 86_401},
    ],
)
def test_settings_reject_invalid_values(values) -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, **values)


def test_production_requires_explicit_server_database_url(monkeypatch) -> None:
    monkeypatch.delenv("DATABASE_URL", raising=False)
    with pytest.raises(
        ValidationError, match="DATABASE_URL must be explicitly configured"
    ):
        Settings(_env_file=None, environment="production")

    with pytest.raises(ValidationError, match="must use a server database"):
        Settings(
            _env_file=None,
            environment="production",
            database_url="sqlite:///./aura.db",
        )


def test_secret_settings_are_redacted_from_repr() -> None:
    configured = Settings(
        _env_file=None,
        openai_api_key="test-openai-secret",
        database_url="postgresql+psycopg://user:database-secret@localhost/aura",
    )

    assert "test-openai-secret" not in repr(configured)
    assert "database-secret" not in repr(configured)


def test_api_runner_uses_configured_port(monkeypatch) -> None:
    from types import SimpleNamespace
    from unittest.mock import patch

    from app import __main__ as api_runner

    monkeypatch.setattr(
        api_runner,
        "settings",
        SimpleNamespace(api_port=8012, environment="test"),
    )
    with patch.object(api_runner.uvicorn, "run") as run_server:
        api_runner.run()

    run_server.assert_called_once_with(
        "app.main:app",
        host="127.0.0.1",
        port=8012,
        reload=False,
    )


def test_api_runner_binds_production_interface(monkeypatch) -> None:
    from types import SimpleNamespace
    from unittest.mock import patch

    from app import __main__ as api_runner

    monkeypatch.setattr(
        api_runner,
        "settings",
        SimpleNamespace(api_port=8000, environment="production"),
    )
    with patch.object(api_runner.uvicorn, "run") as run_server:
        api_runner.run()

    run_server.assert_called_once_with(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
    )
