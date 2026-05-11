"""Runtime settings for the hiring agent."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_env: str = "local"
    database_url: str = "sqlite:///./artifacts/hiring_agent.db"
    openai_api_key: str | None = None
    anthropic_api_key: str | None = None
    embedding_provider: str = "local"
    llm_provider: str = "offline"
    max_context_chars: int = 6000
    score_runs: int = 3
    low_confidence_variance: float = 15.0
    max_cover_letter_retries: int = 2

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()


def resolve_path(path: str | Path) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else ROOT_DIR / candidate

