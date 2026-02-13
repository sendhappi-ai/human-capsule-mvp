from datetime import datetime

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.models.models import Capsule, Entry, User
from app.schemas.entry import EntryCreate, EntryOut
from app.services.ai_service import auto_tag_entry, generate_future_narrative
from app.services.storage_service import build_mock_upload_url

router = APIRouter(prefix="/capsules/{capsule_id}", tags=["entries"])


@router.get("/entries", response_model=list[EntryOut])
def get_entries(capsule_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    capsule = db.query(Capsule).filter(Capsule.id == capsule_id, Capsule.owner_id == current_user.id).first()
    if not capsule:
        raise HTTPException(status_code=404, detail="Capsule not found")
    return db.query(Entry).filter(Entry.capsule_id == capsule_id).order_by(Entry.event_date.asc()).all()


@router.post("/entries", response_model=EntryOut)
def create_entry(
    capsule_id: int,
    payload: EntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    capsule = db.query(Capsule).filter(Capsule.id == capsule_id, Capsule.owner_id == current_user.id).first()
    if not capsule:
        raise HTTPException(status_code=404, detail="Capsule not found")

    combined_text = f"{payload.title} {payload.content or ''}"
    entry = Entry(**payload.model_dump(), capsule_id=capsule_id, ai_tags=auto_tag_entry(combined_text))
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


@router.post("/upload")
async def upload_media(
    capsule_id: int,
    file: UploadFile = File(...),
    title: str = Form(...),
    event_date: datetime = Form(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    capsule = db.query(Capsule).filter(Capsule.id == capsule_id, Capsule.owner_id == current_user.id).first()
    if not capsule:
        raise HTTPException(status_code=404, detail="Capsule not found")
    media_url = build_mock_upload_url(file.filename)
    entry = Entry(
        capsule_id=capsule_id,
        entry_type="media",
        title=title,
        media_url=media_url,
        event_date=event_date,
        ai_tags="media-upload",
    )
    db.add(entry)
    db.commit()
    return {"media_url": media_url}


@router.get("/projection")
def future_projection(
    capsule_id: int,
    years: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    capsule = db.query(Capsule).filter(Capsule.id == capsule_id, Capsule.owner_id == current_user.id).first()
    if not capsule:
        raise HTTPException(status_code=404, detail="Capsule not found")
    entries = db.query(Entry).filter(Entry.capsule_id == capsule_id).all()
    context = " ".join([f"{e.title} {e.content or ''}" for e in entries])
    return {
        "subject_name": capsule.subject_name,
        "years": years,
        "narrative": generate_future_narrative(capsule.subject_name, years, context),
        "disclaimer": "AI projections are speculative and should be reviewed by users.",
    }
