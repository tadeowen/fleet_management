# AI-Powered Driver Evaluation & Fleet Performance Management System

Production-ready full-stack starter for driver scoring, fleet operations, incident tracking, analytics, reporting, notifications, and role-based access.

## Stack

- Backend: Django, Django REST Framework, Simple JWT, PostgreSQL, Celery-ready Redis settings
- Frontend: React, TypeScript, Vite, Material UI-ready dependencies, TailwindCSS, Recharts, Axios
- Deployment: Docker, Docker Compose, Render blueprint, GitHub Actions

## Local Setup

```bash
cd backend
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

```bash
cd frontend
npm install
npm run dev
```

Set `VITE_API_URL=http://localhost:8000/api` for the frontend when needed.

## Main API Areas

- `/api/auth/` login, refresh, register
- `/api/users/`
- `/api/drivers/`
- `/api/vehicles/`
- `/api/trips/`
- `/api/incidents/`
- `/api/evaluations/`
- `/api/recommendations/`
- `/api/reports/`
- `/api/notifications/`
- `/api/analytics/dashboard/`

## Deployment

Use `render.yaml` for Render Blueprint deployment or `docker-compose.yml` for local container orchestration.
