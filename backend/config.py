import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Settings:

    # -----------------------------
    # OpenAI / LLM Configuration
    # -----------------------------
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    # -----------------------------
    # Redis Configuration
    # -----------------------------
    REDIS_HOST: str = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT: int = int(os.getenv("REDIS_PORT", 6379))

    # -----------------------------
    # PostgreSQL Configuration
    # -----------------------------
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "voiceai")
    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "postgres")
    POSTGRES_HOST: str = os.getenv("POSTGRES_HOST", "localhost")
    POSTGRES_PORT: int = int(os.getenv("POSTGRES_PORT", 5432))

    # -----------------------------
    # Speech / Voice Settings
    # -----------------------------
    DEFAULT_LANGUAGE: str = "English"

    SUPPORTED_LANGUAGES = [
        "English",
        "Hindi",
        "Tamil"
    ]

    # -----------------------------
    # Latency Configuration
    # -----------------------------
    MAX_RESPONSE_LATENCY_MS: int = 450


# Create global settings instance
settings = Settings()