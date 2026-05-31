Fleet Management — Backend
==========================

This document explains how to set up, run, and test the backend Django API for the
AI-Powered Driver Evaluation & Fleet Performance Management System.

Prerequisites
- Python 3.12+
- pip
- Redis (for Celery)
- PostgreSQL (recommended for production)
- Docker & docker-compose (optional)

Quick start (local development)

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# PowerShell (Windows)
.venv\Scripts\Activate
pip install --upgrade pip
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and edit environment variables as needed.

3. Apply migrations and create a superuser:

```bash
# Unix / macOS
export DJANGO_SETTINGS_MODULE=config.settings
# Windows (cmd)
set DJANGO_SETTINGS_MODULE=config.settings
python manage.py migrate
python manage.py createsuperuser
```

4. Run the development server:

```bash
python manage.py runserver 0.0.0.0:8000
```

Celery (background tasks)

Start a Celery worker:

```bash
celery -A celery_app.celery worker -l info
```

Start Celery Beat (scheduler):

```bash
celery -A celery_app.celery beat -l info
```

There is a periodic task configured to run nightly to evaluate drivers:
- `apps.evaluations.tasks.evaluate_all_drivers` (configured in `config/settings.py`)

Management commands

- Run evaluations on demand:

```bash
python manage.py run_evaluations --days 30
```

- Collect static files (for production):

```bash
python manage.py collectstatic --noinput
```

Docker

Build the backend image:

```bash
docker build -t fleet-backend -f Dockerfile .
```

Use the provided `docker-compose.yml` at the project root to bring up the full stack (backend, Redis, Postgres, etc.):

```bash
docker-compose up --build
```

Testing

Run the test suite with pytest (ensure `DJANGO_SETTINGS_MODULE` is set):

```bash
export DJANGO_SETTINGS_MODULE=config.settings
pytest
```

Common environment variables
- SECRET_KEY
- DEBUG (true/false)
- DATABASE_URL (recommended for production)
- REDIS_URL
- CLOUDINARY_CLOUD_NAME, CLOUDINARY_API_KEY, CLOUDINARY_API_SECRET
- EMAIL_HOST, EMAIL_PORT, EMAIL_HOST_USER, EMAIL_HOST_PASSWORD
- ALLOWED_HOSTS, FRONTEND_URL, FRONTEND_PROD_URL

Notes for production / Render
- Use PostgreSQL as DATABASE_URL and provision a managed Redis service for Celery.
- Configure Gunicorn (the provided `Dockerfile` runs Gunicorn by default).
- Ensure DEBUG=False and proper ALLOWED_HOSTS and SECRET_KEY are set.
- Serve static files via WhiteNoise or a CDN; run collectstatic during build.

Render deployment
1. Add your repository to Render and allow access.
2. Create a new Web Service with these settings:
   - Environment: `Python`
   - Root directory: `backend`
   - Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   - Start command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
3. Create a new Background Worker for Celery:
   - Environment: `Python`
   - Root directory: `backend`
   - Build command: `pip install -r requirements.txt`
   - Start command: `celery -A celery_app.celery worker -l info`
4. Configure Render environment variables for both services:
   - SECRET_KEY
   - DEBUG=False
   - ALLOWED_HOSTS=.onrender.com
   - DATABASE_URL (from Render PostgreSQL)
   - REDIS_URL (from Redis service or managed Redis)
   - CORS_ALLOWED_ORIGINS=https://<your-frontend>.onrender.com
   - FRONTEND_PROD_URL=https://<your-frontend>.onrender.com
5. Add a managed PostgreSQL database in Render. Copy its connection string into `DATABASE_URL`.
6. Add a managed Redis service or use a Render Redis add-on. Set `REDIS_URL` accordingly.

If you want periodic tasks on Render, add a second background worker or use Render's cron jobs to schedule `celery -A celery_app.celery beat -l info`.

Useful files
- `config/settings.py` — project configuration
- `requirements.txt` — Python dependencies
- `apps/evaluations/services.py` — evaluation algorithm
- `apps/recommendations/engine.py` — recommendation logic
- `apps/evaluations/tasks.py` — Celery periodic evaluation task

Next steps
- I can add step-by-step Render deployment instructions, or
- Produce the `docs/USER_MANUAL.md` with end-user and admin guides.
