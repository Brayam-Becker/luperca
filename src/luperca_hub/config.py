"""Hub settings: every connection string and key, loaded from env vars and `.env`."""

from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class HubSettings(BaseSettings):
    """Connection settings for the stores and the LLM provider.

    Every field maps to the env var of the same name in upper case (e.g. `postgres_host`
    reads `POSTGRES_HOST`). No field has a default: values come only from the environment,
    and each one has a placeholder in `.env.example`.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # PostgreSQL: Ledger store.
    postgres_host: str
    postgres_port: int
    postgres_db: str
    postgres_user: str
    postgres_password: SecretStr

    # MongoDB: source for events and owner feedback.
    mongo_uri: SecretStr
    mongo_db: str

    # Qdrant: Memory store (vectors).
    qdrant_url: str
    qdrant_api_key: SecretStr

    # Neo4j: Brain store (graph).
    neo4j_uri: str
    neo4j_user: str
    neo4j_password: SecretStr

    # SeaweedFS: object storage (data lake), via its S3 gateway.
    seaweedfs_s3_endpoint: str
    seaweedfs_access_key: SecretStr
    seaweedfs_secret_key: SecretStr
    seaweedfs_bucket: str

    # OpenRouter: paid LLM provider.
    openrouter_base_url: str
    openrouter_api_key: SecretStr

    @property
    def postgres_dsn(self) -> SecretStr:
        """Build the PostgreSQL connection string from its parts."""
        password: str = self.postgres_password.get_secret_value()
        return SecretStr(
            f"postgresql://{self.postgres_user}:{password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


@lru_cache(maxsize=1)
def get_settings() -> HubSettings:
    """Load the settings once and reuse them; raises `ValidationError` if any is missing."""
    return HubSettings()  # type: ignore[call-arg]  # fields come from env, not arguments
