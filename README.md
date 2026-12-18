# MedTrack

![CI](https://github.com/isabelwilly3838/Medtrack2/actions/workflows/ci.yml/badge.svg)

A small medication-reminder REST API (Python, FastAPI), built as a student project to demonstrate a CI/CD pipeline combined with Kanban for healthcare software.

> Demo data only. MedTrack stores no real patient data and is not a medical device.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Health check (used by the staging smoke test) |
| GET | `/doses/due` | Doses still due today, sorted by time |
| GET | `/medications` | List medications |
| POST | `/medications` | Add a medication (`name`, `times`) |
| DELETE | `/medications/{name}` | Remove a medication (404 if unknown) |

Interactive API docs: `/docs`

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Run the checks the pipeline runs:

```bash
ruff check .
pytest --cov=app --cov-fail-under=90
```

Or with Docker:

```bash
docker build -t medtrack .
docker run -p 8000:8000 medtrack
```

## CI/CD pipeline

Defined in `.github/workflows/ci.yml`:

1. **build-and-test**: install, lint (ruff), tests with a 90% coverage gate (pytest-cov), dependency scan (pip-audit)
2. **docker**: build the image, scan it (Trivy), push to GHCR tagged with the commit SHA
3. **deploy-staging**: deploy that image to Render, smoke test `/health`
4. **deploy-production**: same image, only after manual approval (GitHub `production` environment)

`main` is protected: changes only through pull requests with a green `build-and-test` check.
`.github/workflows/rollback.yml` redeploys an earlier image (by commit SHA) to production.

## Workflow

Work is planned on a Kanban board (WIP limit 2). Each card is a GitHub issue, implemented on a feature branch with test-driven development, and merged through a pull request that closes the issue.
