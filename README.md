# ProjectSharepointextraction1

## Authentication Service (scaffold)

Flask + Flask-JWT-Extended, PostgreSQL, Redis. All configuration comes from
environment variables (see `.env.example`); the service refuses to start without them.

    python -m venv .venv && . .venv/bin/activate
    pip install -r requirements-dev.txt
    # export JWT_SECRET_KEY, DATABASE_URL, REDIS_URL (see .env.example)
    python wsgi.py
    curl localhost:8000/health          # liveness
    curl localhost:8000/health/ready    # readiness (checks DB)
    pytest && ruff check . && ruff format --check .
