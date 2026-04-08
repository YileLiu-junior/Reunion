import os
from functools import lru_cache
from pathlib import Path

from pydantic import BaseModel
from dotenv import load_dotenv


class Settings(BaseModel):
    data_dir: Path
    diary_path: Path
    projects_path: Path
    deepseek_api_key: str | None = None
    deepseek_base_url: str | None = None


def resolve_root_dir() -> Path:
    return Path(__file__).resolve().parents[3]


@lru_cache
def get_settings() -> Settings:
    root_dir = resolve_root_dir()
    load_dotenv(root_dir / ".env", override=False)
    data_dir = Path(os.getenv("REUNION_DATA_DIR", root_dir / "data")).resolve()
    return Settings(
        data_dir=data_dir,
        diary_path=data_dir / "diary.jsonl",
        projects_path=data_dir / "projects.json",
        deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
        deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
    )
