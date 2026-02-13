from datetime import datetime

from pydantic import BaseModel


class EntryCreate(BaseModel):
    entry_type: str
    title: str
    content: str | None = None
    media_url: str | None = None
    event_date: datetime


class EntryOut(BaseModel):
    id: int
    capsule_id: int
    entry_type: str
    title: str
    content: str | None
    media_url: str | None
    event_date: datetime
    ai_tags: str

    class Config:
        from_attributes = True
