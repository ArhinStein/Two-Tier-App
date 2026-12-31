# Two-Tier App

[![CI](https://github.com/ArhinStein/two-tier-app/actions/workflows/ci.yml/badge.svg)](https://github.com/ArhinStein/two-tier-app/actions/workflows/ci.yml)

A containerized web app with an Nginx frontend and a Python (Flask) backend, run with Docker Compose. I built it to practise container networking, container hardening and automated security checks.

## How it works

```mermaid
flowchart LR
    Browser -->|localhost:8080| Nginx[Nginx frontend]
    Nginx -->|/| Page[Static files]
    Nginx -->|/api/| Flask[Flask backend, port 5000]
```

The browser only talks to Nginx, which forwards `/api/` requests to the backend. The backend has no published port, so it can't be reached directly from outside Docker. Using one address for both also means no CORS setup is needed.

## Run it

You need [Docker](https://docs.docker.com/get-started/get-docker/) with Compose.

```bash
git clone https://github.com/ArhinStein/two-tier-app.git
cd two-tier-app
docker compose up --build
```

Open http://localhost:8080. Press Ctrl+C to stop, then run `docker compose down` to remove the containers.

## API

| Request | Response |
| --- | --- |
| `GET /api/health` | `{"status": "ok"}` |
| `GET /api/hello?name=Ama` | `{"message": "Hello, Ama! Greetings from the backend."}` |

Names longer than 50 characters return a 400 error.

## Security

- Both containers run as non-root users with a read-only file system and no Linux capabilities.
- The app is only published on `127.0.0.1`, so other devices on the network can't open it.
- Nginx sends a Content Security Policy that blocks inline scripts and content from other sites.
- CI scans the commit history for secrets with gitleaks and checks Python dependencies with pip-audit.
- Dependabot proposes updates for Python packages, base images and GitHub Actions.

This is a local demo. A public deployment would also need HTTPS, authentication and rate limiting.

## Run the tests

```bash
pip install -r backend/requirements-dev.txt
pytest
ruff check .
```

CI also builds both images, starts the app and tests it through Nginx.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| The page says the backend can't be reached | Run `docker compose ps`, then `docker compose logs backend` |
| Port 8080 is already in use | Change the first `8080` under `ports` in `compose.yaml` |
| Nginx reports `host not found in upstream` | Start both services with Compose, because the name `backend` only exists on its network |
