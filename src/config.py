"""Configuration management for the AI News Assistant."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # OpenAI Configuration
    openai_api_key: str
    
    # Application Settings
    app_name: str = "AI News Assistant"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # Vector Database Settings
    chroma_persist_directory: str = "./chroma_db"
    collection_name: str = "ai_news"
    
    # LLM Settings
    llm_model: str = "gpt-3.5-turbo"
    embedding_model: str = "text-embedding-3-small"
    temperature: float = 0.7
    max_tokens: int = 1000
    
    # Retrieval Settings
    top_k_results: int = 5
    similarity_threshold: float = 0.7
    
    # Data Settings
    data_directory: str = "./data"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()

