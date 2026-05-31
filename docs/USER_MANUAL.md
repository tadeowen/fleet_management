# User Manual

## Installation

Install backend dependencies, run migrations, create a superuser, then start Django. Install frontend dependencies and start Vite.

## Usage

1. Log in with an administrator account.
2. Add drivers and vehicles.
3. Assign vehicles to drivers.
4. Record trips and incidents.
5. Run evaluations from the dashboard.
6. Review rankings, recommendations, and reports.

## Render Deployment

1. Push the repository to GitHub.
2. Create a Render Blueprint from `render.yaml`.
3. Confirm generated `SECRET_KEY`, `DATABASE_URL`, and `VITE_API_URL`.
4. Run migrations during backend build.
5. Create the first admin with Render shell: `python manage.py createsuperuser`.
