# Human Capsule MVP

Human Capsule is a browser-based 2D platform for building interactive digital time capsules for living or deceased individuals. This MVP includes authentication, capsule management, timeline entries, AI-assisted tagging/projections, ethical safeguards, and share-ready timeline views.

## Architecture

- **Frontend**: React + Vite, responsive UI for desktop/mobile.
- **Backend**: FastAPI REST API.
- **DB**: PostgreSQL via SQLAlchemy.
- **Storage**: S3-compatible upload URL scaffold (mock URL in MVP).
- **AI hooks**: Service layer placeholders for OpenAI, Hugging Face, and voice APIs.

## File Structure

- `backend/app/main.py` – FastAPI app entrypoint.
- `backend/app/api/` – Auth, capsules, entries, projections endpoints.
- `backend/app/models/models.py` – SQLAlchemy models.
- `backend/app/services/ai_service.py` – NLP tagging + projection text generation placeholder.
- `backend/scripts/seed_db.py` – Demo user/capsule/entries seed script.
- `frontend/src/pages/` – Login, Dashboard, Capsule Timeline pages.
- `frontend/src/components/Timeline.jsx` – Clickable timeline cards + media rendering.

## Setup

### 1) Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set real API keys and DB credentials in `.env`.

Run API:

```bash
uvicorn app.main:app --reload --port 8000
```

Seed sample data:

```bash
PYTHONPATH=. python scripts/seed_db.py
```

### 2) Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

## Environment Variables

Backend (`backend/.env`):
- `DATABASE_URL`
- `JWT_SECRET_KEY`
- `OPENAI_API_KEY`
- `HUGGINGFACE_API_KEY`
- `ELEVENLABS_API_KEY`
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_BUCKET_NAME`
- `FRONTEND_ORIGIN`

Frontend (`frontend/.env`):
- `VITE_API_URL`

## MVP Feature Coverage

- Email/password signup + login (JWT).
- Multi-capsule dashboard per user.
- Timeline entries (text/media) with basic AI milestone auto-tagging.
- Future narrative projection endpoint with speculation disclaimer.
- Consent checkbox required during capsule creation.
- Privacy scaffolding (`privacy_level`) + deletion via cascade on user/capsule removal.
- Freemium messaging in dashboard (premium flag supported at user level).

## Next Steps

- Replace mock storage uploader with real S3 signed URLs.
- Connect OpenAI/Hugging Face/ElevenLabs SDK calls in service layer.
- Add OAuth (Google), report/video export workers, and ancestry API connectors.
- Add moderation, audit logging, and stricter GDPR workflows (data export and explicit erase UX).
