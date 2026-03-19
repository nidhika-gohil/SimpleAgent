from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]
env_path = BASE_DIR / ".env"

class Settings(BaseSettings):
    UVICORN_PORT: int
    HOST: str
    DEBUG: bool
    RELOAD: bool
    OPENAI_API_KEY: str

    model_config = SettingsConfigDict(
        env_file=env_path
    )

settings = Settings()