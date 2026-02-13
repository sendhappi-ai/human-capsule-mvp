from datetime import datetime

from app.db.database import Base, SessionLocal, engine
from app.models.models import Capsule, Entry, User
from app.services.auth_service import hash_password

Base.metadata.create_all(bind=engine)

db = SessionLocal()

user = db.query(User).filter(User.email == "demo@humancapsule.ai").first()
if not user:
    user = User(
        email="demo@humancapsule.ai",
        full_name="Demo User",
        hashed_password=hash_password("password123"),
        is_premium=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

capsule = db.query(Capsule).filter(Capsule.owner_id == user.id, Capsule.subject_name == "Carter").first()
if not capsule:
    capsule = Capsule(
        title="Carter's Journey",
        subject_name="Carter",
        subject_status="living",
        consent_confirmed=True,
        owner_id=user.id,
    )
    db.add(capsule)
    db.commit()
    db.refresh(capsule)

if not db.query(Entry).filter(Entry.capsule_id == capsule.id).first():
    db.add_all(
        [
            Entry(
                capsule_id=capsule.id,
                entry_type="text",
                title="First Steps",
                content="Carter took his first steps today!",
                event_date=datetime(2020, 5, 4),
                ai_tags="milestone-first-time",
            ),
            Entry(
                capsule_id=capsule.id,
                entry_type="text",
                title="Lacrosse Tournament",
                content="Carter wins lacrosse tournament.",
                event_date=datetime(2031, 7, 12),
                ai_tags="achievement",
            ),
        ]
    )
    db.commit()

print("Seed data ready: demo@humancapsule.ai / password123")
db.close()
