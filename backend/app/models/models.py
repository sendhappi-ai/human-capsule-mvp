from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.db.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    is_premium = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    capsules = relationship("Capsule", back_populates="owner", cascade="all, delete")


class Capsule(Base):
    __tablename__ = "capsules"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    subject_name = Column(String(255), nullable=False)
    subject_status = Column(String(50), nullable=False, default="living")
    consent_confirmed = Column(Boolean, default=False)
    privacy_level = Column(String(30), default="private")
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="capsules")
    entries = relationship("Entry", back_populates="capsule", cascade="all, delete")


class Entry(Base):
    __tablename__ = "entries"

    id = Column(Integer, primary_key=True, index=True)
    capsule_id = Column(Integer, ForeignKey("capsules.id", ondelete="CASCADE"), nullable=False)
    entry_type = Column(String(30), nullable=False)
    title = Column(String(255), nullable=False)
    content = Column(Text)
    media_url = Column(Text)
    event_date = Column(DateTime, nullable=False)
    ai_tags = Column(String(255), default="")
    created_at = Column(DateTime, default=datetime.utcnow)

    capsule = relationship("Capsule", back_populates="entries")
