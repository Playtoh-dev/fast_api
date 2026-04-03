## Docker Setup

### Prerequisites
- Docker Desktop installed and running.
- SQL Server reachable from your machine (container uses `.env` values).

### Run with Docker Compose
```bash
docker compose up --build
```

- FastAPI backend is available at `http://localhost:8000`.
- Flask frontend is available at `http://localhost:5050`.

### Container-to-container communication
- Flask frontend container calls FastAPI using `API_BASE_URL=http://backend:8000`.
- `backend` is the Docker service name and is resolved automatically by Docker DNS on the compose network.

### Environment variables
- Compose loads variables from `.env`.
- `DB_HOST` is overridden to `host.docker.internal` so the container can reach a DB running on your host machine.

### Stop containers
```bash
docker compose down
```