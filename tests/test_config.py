"""Offline checks that `HubSettings` and `.env.example` stay in sync."""

from pathlib import Path

import pytest

from luperca_hub.config import HubSettings

ENV_EXAMPLE: Path = Path(__file__).resolve().parents[1] / ".env.example"


def read_env_example() -> dict[str, str]:
    """Parse `KEY=value` lines from `.env.example`, ignoring comments and blanks."""
    entries: dict[str, str] = {}
    for line in ENV_EXAMPLE.read_text(encoding="utf-8").splitlines():
        stripped: str = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        key, _, value = stripped.partition("=")
        entries[key.strip()] = value.strip()
    return entries


def test_every_setting_has_an_env_example_entry() -> None:
    expected: set[str] = {name.upper() for name in HubSettings.model_fields}
    assert expected == set(read_env_example())


def test_settings_load_from_env_example_values(monkeypatch: pytest.MonkeyPatch) -> None:
    for key, value in read_env_example().items():
        monkeypatch.setenv(key, value)
    settings: HubSettings = HubSettings(_env_file=None)  # type: ignore[call-arg]
    assert settings.postgres_port == 5432
    assert settings.openrouter_api_key.get_secret_value() == "change-me"
    assert "change-me" not in str(settings.openrouter_api_key)  # secrets stay masked
