# app/core/config.py

from functools import lru_cache

from pydantic import ConfigDict
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Centralized application configuration.
    Reads values from .env automatically.
    """

    # =====================================================
    # APP CONFIG
    # =====================================================

    APP_NAME: str = "Enterprise Contract AI"

    APP_ENV: str = "development"

    LOG_LEVEL: str = "INFO"

    # =====================================================
    # LLM CONFIG
    # =====================================================

    OLLAMA_BASE_URL: str

    PRIMARY_MODEL: str

    FALLBACK_MODEL: str

    # =====================================================
    # EMBEDDINGS
    # =====================================================

    EMBEDDING_MODEL: str

    # =====================================================
    # STORAGE
    # =====================================================

    VECTOR_DB_PATH: str

    RAW_DOC_PATH: str

    PROCESSED_DOC_PATH: str

    # =====================================================
    # RETRIEVAL
    # =====================================================

    TOP_K_RETRIEVAL: int = 5

    MAX_CHUNK_SIZE: int = 1000

    CHUNK_OVERLAP: int = 200

    # =====================================================
    # FEATURES
    # =====================================================

    ENABLE_GUARDRAILS: bool = True

    ENABLE_RAG_EVALUATION: bool = True

    # =====================================================
    # Pydantic Settings Config
    # =====================================================

    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )


# =====================================================
# CACHED SETTINGS INSTANCE
# =====================================================

@lru_cache()
def get_settings():
    """
    Returns cached settings instance.
    Prevents reloading .env multiple times.
    """

    return Settings()


# =====================================================
# GLOBAL SETTINGS OBJECT
# =====================================================

settings = get_settings()