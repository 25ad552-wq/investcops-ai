"""
Configuration Management
Environment-based configuration for agents and orchestrator
"""

import os
from typing import Optional


class Config:
    """Configuration class for loading environment variables."""
    
    # Environment
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    # Agent communication
    AGENTS_SERVICE_URL: str = os.getenv("AGENTS_SERVICE_URL", "http://localhost:8001")
    BACKEND_SERVICE_URL: str = os.getenv("BACKEND_SERVICE_URL", "http://localhost:8000")
    
    # LLM Configuration (to be populated)
    # OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    # MODEL_NAME: str = os.getenv("MODEL_NAME", "gpt-4")
    
    # Graph Database (Neo4j) - To be configured
    # NEO4J_URI: Optional[str] = os.getenv("NEO4J_URI")
    # NEO4J_USERNAME: Optional[str] = os.getenv("NEO4J_USERNAME")
    # NEO4J_PASSWORD: Optional[str] = os.getenv("NEO4J_PASSWORD")
    
    # PostgreSQL - To be configured
    # DATABASE_URL: Optional[str] = os.getenv("DATABASE_URL")
    
    @classmethod
    def validate(cls) -> bool:
        """Validate critical configuration."""
        # Add validation logic as needed
        return True
