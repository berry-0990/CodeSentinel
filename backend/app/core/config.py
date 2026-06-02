from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "CodeSentinel API"
    API_V1_PREFIX: str = "/api"
    FRONTEND_ORIGIN: str = "http://localhost:5173"

    JWT_SECRET: str = "replace-me-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 8

    GITHUB_TOKEN: str | None = None
    NVD_API_KEY: str | None = None
    ENABLE_LIVE_CVE_FETCH: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
