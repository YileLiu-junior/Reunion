import json
from pathlib import Path

from app.models.schemas import EntryRecord
from pydantic import ValidationError


def ensure_data_files(diary_path: Path, projects_path: Path) -> None:
    diary_path.parent.mkdir(parents=True, exist_ok=True)
    if not diary_path.exists():
        diary_path.write_text("", encoding="utf-8")
    if not projects_path.exists():
        raise RuntimeError("projects.json 不存在。")


def append_entry(entry: EntryRecord, diary_path: Path) -> None:
    diary_path.parent.mkdir(parents=True, exist_ok=True)
    with diary_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry.model_dump(), ensure_ascii=False) + "\n")


def read_entries(diary_path: Path) -> list[EntryRecord]:
    if not diary_path.exists():
        return []

    items: list[EntryRecord] = []
    for line in diary_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            items.append(EntryRecord.model_validate(json.loads(line)))
        except (json.JSONDecodeError, ValidationError) as exc:
            raise RuntimeError("diary.jsonl 存在无效记录。") from exc

    return sorted(items, key=lambda item: item.timestamp, reverse=True)
