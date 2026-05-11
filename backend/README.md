# Campus Market Backend

FastAPI + SQLAlchemy + SQLite backend for the campus second-hand marketplace.

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

Create an admin user for the Vue control panel:

```bash
python scripts/create_admin.py
```

The SQLite database is created at `backend/campus_market.db` on first start.
