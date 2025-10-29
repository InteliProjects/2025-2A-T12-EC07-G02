from pydantic_settings import BaseSettings
import secrets

class Settings(BaseSettings):

    SECRET_KEY: str = secrets.token_urlsafe(32)
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120

    class Config:
        # O Pydantic V2 usa pydantic_settings para gerenciar configurações
        # Se você tiver um arquivo .env, ele será carregado automaticamente.
        env_file = ".env"
        env_file_encoding = 'utf-8'

settings = Settings()
