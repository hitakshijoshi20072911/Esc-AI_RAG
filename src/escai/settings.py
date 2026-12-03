from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import AliasChoices, Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration. Environment variables use the ESCAI_ prefix."""

    model_config = SettingsConfigDict(
        env_prefix="ESCAI_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    groq_api_key: SecretStr | None = Field(default=None, validation_alias=AliasChoices("GROQ_API_KEY", "ESCAI_GROQ_API_KEY"))
    groq_model: str = Field(default="openai/gpt-oss-120b", validation_alias=AliasChoices("GROQ_MODEL", "ESCAI_GROQ_MODEL"))
    data_dir: Path = Path("data")
    index_dir: Path = Path("data/indexes")
    templates_dir: Path = Path("data/templates")
    db_path: Path = Path("data/escai.sqlite3")
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    reranker_model: str = "BAAI/bge-reranker-base"
    device: str = "cpu"
    reranker_enabled: bool = True
    sparse_top_k: int = 8
    dense_top_k: int = 8
    rerank_candidates: int = 20
    final_top_k: int = 3
    rrf_k: int = 60
    mmr_lambda: float = 0.7
    api_token: SecretStr | None = Field(default=None, validation_alias=AliasChoices("ESCAI_API_TOKEN", "API_TOKEN"))
    api_url: str = "http://127.0.0.1:8000"
    request_timeout_seconds: float = 120.0

    @field_validator("device")
    @classmethod
    def validate_device(cls, value: str) -> str:
        allowed = {"cpu", "cuda", "mps"}
        if value not in allowed:
            raise ValueError(f"device must be one of {sorted(allowed)}")
        return value

    @field_validator("mmr_lambda")
    @classmethod
    def validate_mmr_lambda(cls, value: float) -> float:
        if not 0.0 <= value <= 1.0:
            raise ValueError("mmr_lambda must be between 0 and 1")
        return value

    @field_validator("request_timeout_seconds")
    @classmethod
    def validate_request_timeout(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("request_timeout_seconds must be positive")
        return value

    @field_validator("sparse_top_k", "dense_top_k", "rerank_candidates", "final_top_k", "rrf_k")
    @classmethod
    def validate_positive(cls, value: int) -> int:
        if value < 1:
            raise ValueError("retrieval limits must be positive")
        return value


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
