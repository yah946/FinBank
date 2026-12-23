from functools import lru_cache
from os import getenv
from pydantic_settings import BaseSettings, SettingsConfigDict

class Setting(BaseSettings):
    POSTGRESQL_USER:str = getenv("POSTGRESQL_USER") 
    POSTGRESQL_PASSWORD:str = getenv("POSTGRESQL_PASSWORD") 
    POSTGRESQL_HOST:str = getenv("POSTGRESQL_HOST") 
    POSTGRESQL_PORT:int = getenv("POSTGRESQL_PORT") 
    POSTGRESQL_DB:str = getenv("POSTGRESQL_DB") 
    DB_ECHO:bool = False
    JWT_SECRET_KEY: str = getenv("JWT_SECRET_KEY")
    JWT_ALGORITHM: str = getenv("JWT_ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
    REFRESH_TOKEN_EXPIRE_MINUTES: int = getenv("REFRESH_TOKEN_EXPIRE_MINUTES")
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def database_url(self)->str:
        return (
            f"postgresql+asyncpg://{self.POSTGRESQL_USER}:{self.POSTGRESQL_PASSWORD}"
            f"@{self.POSTGRESQL_HOST}:{self.POSTGRESQL_PORT}/{self.POSTGRESQL_DB}"
        )

@lru_cache
def get_settings()->Setting:
    return Setting()

settings = get_settings()