from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações lidas do ambiente ou do arquivo .env."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_nome: str = "Minha API"
    database_url: str = "sqlite:///./app.db"
    cors_origens: list[str] = ["http://localhost:5173"]


settings = Settings()
