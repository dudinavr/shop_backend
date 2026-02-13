from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    SQLALCHEMY_VERBOSE: bool = Field(default=False)
    DATABASE_URI: str = Field(
        default="postgresql+asyncpg://postgres:postgres@db:5432/database"
    )

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()  # type: ignore[call-arg]
