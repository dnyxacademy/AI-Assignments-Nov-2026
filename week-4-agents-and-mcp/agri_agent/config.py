from dataclasses import dataclass
import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # Environment variables can also be supplied directly by the shell/platform.

@dataclass(frozen=True)
class Settings:
    gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")
    model: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    chroma_path: str = os.getenv("CHROMA_PATH", "./chroma_db")
    collection_name: str = os.getenv("CHROMA_COLLECTION", "agriculture_knowledge")
    embedding_model: str = os.getenv(
        "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
    )
    output_dir: str = os.getenv("AGENT_OUTPUT_DIR", "./agent_output")
    max_steps: int = int(os.getenv("AGENT_MAX_STEPS", "5"))
    max_tokens: int = int(os.getenv("AGENT_MAX_TOKENS", "12000"))
    requests_per_minute: int = int(os.getenv("RATE_LIMIT_PER_MINUTE", "10"))
    # Set these only after checking the current provider pricing for your model.
    input_cost_per_million: float = float(os.getenv("INPUT_COST_PER_MILLION", "0"))
    output_cost_per_million: float = float(os.getenv("OUTPUT_COST_PER_MILLION", "0"))

settings = Settings()
