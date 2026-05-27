import os
from typing import List, Union
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_ignore_empty=True, extra="ignore"
    )
    
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "EventSphere API"
    
    # Security Configuration
    SECRET_KEY: str = "eventsphere_super_secret_jwt_signing_key_for_development_purposes_only"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15  # 15 minutes (secure production default)
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30  # 30 days
    
    # CORS Origins (comma-separated string or list)
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ]

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        return v

    # PostgreSQL Database Configurations
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_DB: str = "eventsphere"
    POSTGRES_PORT: int = 5432
    DATABASE_URL: str = ""

    @field_validator("DATABASE_URL", mode="before")
    @classmethod
    def assemble_db_url(cls, v: str, info) -> str:
        if v:
            return v
        
        # Check values from the fields
        server = info.data.get("POSTGRES_SERVER", "localhost")
        user = info.data.get("POSTGRES_USER", "postgres")
        pw = info.data.get("POSTGRES_PASSWORD", "postgres")
        db = info.data.get("POSTGRES_DB", "eventsphere")
        port = info.data.get("POSTGRES_PORT", 5432)
        
        # Return PostgreSQL connection string
        return f"postgresql://{user}:{pw}@{server}:{port}/{db}"

settings = Settings()
