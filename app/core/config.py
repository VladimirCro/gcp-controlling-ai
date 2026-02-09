from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    ENV: str = "dev"
    PORT: int = 8080

    GCP_PROJECT_ID: str | None = None
    GCP_REGION: str = "europe-west3"
    VERTEX_LOCATION: str = "europe-west3"
    VERTEX_MODEL: str = "gemini-1.5-pro"

    BQ_DATASET: str | None = None
    BQ_LOCATION: str = "EU"

settings = Settings()
