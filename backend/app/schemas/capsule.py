from datetime import datetime

from pydantic import BaseModel, Field


class CapsuleCreate(BaseModel):
    title: str
    subject_name: str
    subject_status: str = Field(default="living", pattern="^(living|deceased)$")
    consent_confirmed: bool
    privacy_level: str = "private"


class CapsuleOut(BaseModel):
    id: int
    title: str
    subject_name: str
    subject_status: str
    consent_confirmed: bool
    privacy_level: str
    created_at: datetime

    class Config:
        from_attributes = True
