from pydantic_settings import BaseSettings
from enum import Enum
import os

class Environment(str, Enum):
    DEVELOPMENT = "development"
    PRODUCTION = "production"

class Settings(BaseSettings):
    ENVIRONMENT: Environment = Environment.DEVELOPMENT
    DB_HOST: str
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str
    DB_PORT: int
    API_URL: str

    class Config:
        env_file = f".env.{os.getenv('ENVIRONMENT', 'development')}"

settings = Settings()