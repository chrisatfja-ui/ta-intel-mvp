TA Intelligence — MVP (demo)

Contents:
- docker-compose.yml
- backend/ (FastAPI app)
- poller/ (RSS poller)
- etl/ (careers ETL script)
- frontend/ (minimal React app)

Quick start (requires Docker Desktop):
1. unzip the repo and cd into ta-intel-mvp
2. docker-compose up --build
3. Backend API: http://localhost:8000
4. Frontend: http://localhost:3000

Notes:
- Backend will attempt to use the DATABASE_URL env. If it cannot reach Postgres it will fallback to a local SQLite file for demo purposes.
- This is a demo skeleton intended for testing and handoff to a developer. Do not use default credentials in production.
