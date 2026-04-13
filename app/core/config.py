from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str = "Estudo API"
    VERSION: str = "0.1.0"
    API_V1_PREFIX: str = "/api/v1"
    ENVIRONMENT: str = "dev"
    SECRET_KEY: str 
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)


settings = Settings()
