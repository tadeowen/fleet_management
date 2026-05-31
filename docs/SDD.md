# Software Design Document

## Architecture

React communicates with Django REST Framework through JWT-protected REST endpoints. Django owns domain logic, scoring, recommendations, reporting metadata, and analytics aggregation. PostgreSQL is the production data store, Redis is available for Celery tasks and future scheduled notifications.

## Data Model

Core tables: Users, Drivers, Vehicles, DriverAssignments, Trips, Incidents, Evaluations, Recommendations, Notifications, Reports, AuditLogs, DashboardMetrics.

Relationships:

- User can map to one Driver profile.
- Driver has many Trips, Incidents, Evaluations, Recommendations, and Vehicle assignments.
- Vehicle has many Trips, Incidents, and assignments.
- Evaluation has many Recommendations.
- Notification belongs to one User.

## Scoring Formula

`performance = safety * 0.30 + punctuality * 0.25 + fuel_efficiency * 0.20 + attendance * 0.15 + customer_satisfaction * 0.10`
