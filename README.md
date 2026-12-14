# NorthSouth Triangle Hub (Phase 1)

Public website for the NorthSouth Foundation Research Triangle chapter. Flask + SQLAlchemy + Bootstrap 5, NorthSouth forest-green and gold responsive UI.

## Run locally
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python run.py                                        # http://127.0.0.1:5000

## Deploy (Render)
Build: `pip install -r requirements.txt` | Start: `gunicorn run:app`
Env vars: `SECRET_KEY`, `DATABASE_URL` (Neon/Supabase PostgreSQL). Without `DATABASE_URL` it uses local SQLite.
