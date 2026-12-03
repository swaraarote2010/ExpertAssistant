from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Expert Assistant API"
    MONGODB_URI: str
    MONGODB_DB_NAME: str = "expert_assistant"
    JWT_SECRET_KEY: str = "change-me-in-env-32-chars-minimum"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 720
    FRONTEND_ORIGINS: str = "http://localhost:3000,http://localhost:3001"
    UPLOAD_DIR: str = "uploads"
    COOKIE_SECURE: bool = False  # Keep False on http://localhost; True on HTTPS (Day 3)

    @property
    def cors_origins(self) -> list[str]:
        return [o.strip().rstrip("/") for o in self.FRONTEND_ORIGINS.split(",") if o.strip()]

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()