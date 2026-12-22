"""Tests for application configuration."""

import pytest

from skeleton.config import Config


def test_config_defaults() -> None:
    """Test that Config has sensible defaults."""
    config = Config()
    assert config.kafka_brokers == "localhost:9092"
    assert config.sentry_dsn == ""
    assert config.build_git_version == "dev"
    assert config.build_git_commit == "none"
    assert config.build_date == "unknown"


def test_config_custom_values() -> None:
    """Test that Config accepts custom values."""
    config = Config(
        kafka_brokers="broker1:9092,broker2:9092",
        sentry_dsn="https://example@sentry.io/123",
    )
    assert config.kafka_brokers == "broker1:9092,broker2:9092"
    assert config.sentry_dsn == "https://example@sentry.io/123"


def test_config_from_fixture(config: Config) -> None:
    """Test that config fixture provides valid configuration."""
    assert config.kafka_brokers == "localhost:9092"
    assert config.sentry_dsn == ""
    assert config.build_git_version == "test"
    assert config.build_git_commit == "abc123"
    assert config.build_date == "2024-01-01"


def test_config_reads_build_metadata_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that Config reads the variable names the Dockerfile sets."""
    monkeypatch.setenv("BUILD_GIT_VERSION", "v1.2.3")
    monkeypatch.setenv("BUILD_GIT_COMMIT", "deadbee")
    monkeypatch.setenv("BUILD_DATE", "2026-01-02T03:04:05Z")
    config = Config()
    assert config.build_git_version == "v1.2.3"
    assert config.build_git_commit == "deadbee"
    assert config.build_date == "2026-01-02T03:04:05Z"
