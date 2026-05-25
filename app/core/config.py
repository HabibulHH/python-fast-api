from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # postgresql+psycopg uses the psycopg (v3) driver.
    database_url: str = "postgresql+psycopg://innosoace@localhost:5432/pythonapp"


settings = Settings()
