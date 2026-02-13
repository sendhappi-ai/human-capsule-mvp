from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.models.models import Capsule, User
from app.schemas.capsule import CapsuleCreate, CapsuleOut

router = APIRouter(prefix="/capsules", tags=["capsules"])


@router.get("/", response_model=list[CapsuleOut])
def list_capsules(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Capsule).filter(Capsule.owner_id == current_user.id).order_by(Capsule.created_at.desc()).all()


@router.post("/", response_model=CapsuleOut, status_code=status.HTTP_201_CREATED)
def create_capsule(payload: CapsuleCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not payload.consent_confirmed:
        raise HTTPException(status_code=400, detail="Consent confirmation is required")

    capsule = Capsule(**payload.model_dump(), owner_id=current_user.id)
    db.add(capsule)
    db.commit()
    db.refresh(capsule)
    return capsule
