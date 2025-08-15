
from pydantic import BaseSettings, Field, PostgresDsn

class Settings(BaseSettings):
    DATABASE_URL: PostgresDsn = Field(..., env="DATABASE_URL")
    SECRET_KEY: str = Field(..., env="SECRET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(60 * 24, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    COOKIE_SECURE: bool = Field(False, env="COOKIE_SECURE")
    APP_NAME: str = Field("FastAPI Auth Demo", env="APP_NAME")
    ENV: str = Field("dev", env="ENV")

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
