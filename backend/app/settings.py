from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    embedding_dim: int = 384
    embed_provider: str = "hash"  # hash | (later: openai | sbert)

settings = Settings()
