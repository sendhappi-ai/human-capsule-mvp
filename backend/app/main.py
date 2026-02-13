from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth, capsules, entries
from app.core.config import settings
from app.db.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api")
app.include_router(capsules.router, prefix="/api")
app.include_router(entries.router, prefix="/api")


@app.get("/health")
def health_check():
    return {"status": "ok"}
