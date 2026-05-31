# Render Deployment Guide

This guide explains how to deploy the Fleet Management backend and frontend on Render.

## Backend Deployment

1. Add the repository to Render.
2. Create a new Web Service with these settings:
   - Environment: `Python`
   - Root directory: `backend`
   - Build command:
     ```bash
     pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
     ```
   - Start command:
     ```bash
     gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
     ```
3. Set environment variables for the backend service:
   - `SECRET_KEY` (generate in Render or use your own secret)
   - `DEBUG=false`
   - `ALLOWED_HOSTS=.onrender.com`
   - `DATABASE_URL` (use the Render managed PostgreSQL connection string)
   - `REDIS_URL` (use the Render Redis service connection string)
   - `CORS_ALLOWED_ORIGINS=https://<your-frontend-service>.onrender.com`
   - `FRONTEND_PROD_URL=https://<your-frontend-service>.onrender.com`

## Celery Worker Deployment

Render requires a background worker for Celery tasks.

1. Create a new Background Worker:
   - Environment: `Python`
   - Root directory: `backend`
   - Build command:
     ```bash
     pip install -r requirements.txt
     ```
   - Start command:
     ```bash
     celery -A celery_app.celery worker -l info
     ```
2. Use the same environment variables as the backend service.

### Optional: Periodic Tasks

If you want scheduled tasks on Render, you can use one of the following:
- Add a second worker service to run:
  ```bash
  celery -A celery_app.celery beat -l info
  ```
- Or use Render Cron Jobs to call a management command on schedule.

## Frontend Deployment

1. Create a new Static Site service:
   - Root directory: `frontend`
   - Build command:
     ```bash
     npm install && npm run build
     ```
   - Static publish path: `dist`
2. Set a frontend environment variable:
   - `VITE_API_URL=https://<your-backend-service>.onrender.com/api`

## Database Deployment

Use Render Managed PostgreSQL for production. Configure the database as:
- Name: `fleet_db`
- User: e.g. `fleet_user`
- Password: secure value
- Host: Render-provided host

Then set `DATABASE_URL` on backend and worker services.

## Redis Deployment

Use a managed Redis add-on or a separate Render Redis service:
- Set `REDIS_URL` for backend and worker services.

## Environment Variables

Required:
- `SECRET_KEY`
- `DEBUG=false`
- `DATABASE_URL`
- `REDIS_URL`
- `ALLOWED_HOSTS=.onrender.com`
- `CORS_ALLOWED_ORIGINS=https://<frontend-service>.onrender.com`
- `FRONTEND_PROD_URL=https://<frontend-service>.onrender.com`

Optional:
- `EMAIL_BACKEND`
- `EMAIL_HOST`
- `EMAIL_PORT`
- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET`
- `SENTRY_DSN`

## Render Manifest

The repository includes `render.yaml` with:
- `fleet-performance-backend` web service
- `fleet-performance-worker` worker service
- `fleet-performance-frontend` static site service

Update the service names and URLs as needed.

## Verification

After deployment:
- Visit the frontend URL to confirm the app loads.
- Use the backend `/api/schema/swagger-ui/` endpoint to confirm API availability.
- Check the worker logs for Celery startup and task execution.

## Troubleshooting

- If migrations fail, verify `DATABASE_URL` and the database service.
- If Celery cannot connect, verify `REDIS_URL`.
- If CORS issues appear, verify `CORS_ALLOWED_ORIGINS` includes the frontend host.
