# API Documentation

All authenticated endpoints use `Authorization: Bearer <access_token>`.

## Authentication

`POST /api/auth/login/`

```json
{ "username": "admin", "password": "password" }
```

`POST /api/auth/register/`

## Fleet Resources

Standard list/create/retrieve/update/delete endpoints:

- `/api/drivers/`
- `/api/vehicles/`
- `/api/vehicles/assignments/`
- `/api/trips/`
- `/api/incidents/`
- `/api/evaluations/`
- `/api/recommendations/`
- `/api/reports/`
- `/api/notifications/`

## Actions

- `POST /api/trips/{id}/complete/`
- `POST /api/evaluations/run/`
- `GET /api/evaluations/rankings/`
- `POST /api/reports/generate/`
- `POST /api/notifications/{id}/mark_read/`
- `GET /api/analytics/dashboard/`
