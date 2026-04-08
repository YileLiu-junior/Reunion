from datetime import datetime, time

from fastapi import APIRouter, HTTPException, Query, status

from app.core.config import get_settings
from app.models.schemas import EntriesResponse, EntryRecord, RecordRequest, RecordResponse
from app.services.parser import parse_entry
from app.services.storage import append_entry, ensure_data_files, read_entries

router = APIRouter(prefix="/api")


def format_raw_text(payload: RecordRequest) -> str:
    sections = [
        ("做了什么", payload.did_what),
        ("满意的地方", payload.went_well),
        ("不满意的地方", payload.went_poorly),
        ("明天的计划", payload.tomorrow_plan),
    ]
    return "\n\n".join(f"{title}\n{content.strip()}" for title, content in sections)


@router.post("/record", response_model=RecordResponse, status_code=status.HTTP_201_CREATED)
def record_entry(payload: RecordRequest) -> RecordResponse:
    settings = get_settings()
    try:
        ensure_data_files(settings.diary_path, settings.projects_path)
        raw_text = format_raw_text(payload)
        parsed = parse_entry(raw_text, settings.projects_path, settings)
        now = datetime.now().astimezone()
        entry_date = payload.entry_date or now.date()
        entry_timestamp = int(datetime.combine(entry_date, time(hour=12), tzinfo=now.tzinfo).timestamp())
        entry = EntryRecord(
            date=entry_date.isoformat(),
            timestamp=entry_timestamp,
            raw_text=raw_text,
            sections={
                "did_what": payload.did_what.strip(),
                "went_well": payload.went_well.strip(),
                "went_poorly": payload.went_poorly.strip(),
                "tomorrow_plan": payload.tomorrow_plan.strip(),
            },
            projects=parsed["projects"],
            events=parsed["events"],
            summary=parsed["summary"],
        )
        append_entry(entry, settings.diary_path)
        return RecordResponse(message="记录已保存。", entry=entry)
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except OSError as exc:
        raise HTTPException(status_code=500, detail="写入日记失败。") from exc


@router.get("/entries", response_model=EntriesResponse)
def get_entries(
    date: str | None = Query(default=None),
    project: str | None = Query(default=None),
) -> EntriesResponse:
    settings = get_settings()
    try:
        ensure_data_files(settings.diary_path, settings.projects_path)
        items = read_entries(settings.diary_path)
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except OSError as exc:
        raise HTTPException(status_code=500, detail="读取日记失败。") from exc

    filtered = items
    if date:
        filtered = [item for item in filtered if item.date == date]
    if project:
        filtered = [item for item in filtered if project in item.projects]

    available_projects = sorted({tag for item in items for tag in item.projects})

    return EntriesResponse(
        items=filtered,
        available_projects=available_projects,
        filters={"date": date, "project": project},
    )
