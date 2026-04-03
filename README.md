# fast_api

Monorepo layout:

- **`backend/`** — FastAPI app (`main.py`, `app/`, `data/`, `pyproject.toml`). Run locally: `cd backend && uv sync && uv run uvicorn main:app --reload`.
- **`frontend/`** — Flask UI that calls the API. Run locally: `cd frontend && pip install -r requirements.txt && python app.py`.

Docker: see [README.Docker.md](README.Docker.md).
