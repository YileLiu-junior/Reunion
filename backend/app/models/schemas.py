from datetime import date
from typing import Any

from pydantic import BaseModel, Field, model_validator


class RecordRequest(BaseModel):
    entry_date: date | None = None
    did_what: str = Field(default="")
    went_well: str = Field(default="")
    went_poorly: str = Field(default="")
    tomorrow_plan: str = Field(default="")

    @model_validator(mode="after")
    def validate_any_content(self) -> "RecordRequest":
        if not any(
            section.strip()
            for section in (
                self.did_what,
                self.went_well,
                self.went_poorly,
                self.tomorrow_plan,
            )
        ):
            raise ValueError("至少填写一项回顾内容。")
        return self


class EntryRecord(BaseModel):
    date: str
    timestamp: int
    raw_text: str
    sections: dict[str, str]
    projects: list[str]
    events: list[dict[str, str]]
    summary: str


class RecordResponse(BaseModel):
    message: str
    entry: EntryRecord


class EntriesResponse(BaseModel):
    items: list[EntryRecord]
    available_projects: list[str]
    filters: dict[str, Any]
