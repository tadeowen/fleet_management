# Software Requirements Specification

## Scope

FleetScore automates driver evaluation for organizations that manage transport fleets. It records drivers, vehicles, trips, incidents, evaluations, recommendations, reports, and notifications.

## Functional Requirements

- Users authenticate with JWT and operate as Administrator, Supervisor, or Driver.
- Administrators manage users, drivers, vehicles, trips, incidents, evaluations, reports, notifications, and scoring settings.
- Supervisors monitor trips, record incidents, generate reports, and run evaluations.
- Drivers view their profile, scores, rankings, reports, and recommendations.
- The system computes safety, punctuality, fuel efficiency, attendance, customer satisfaction, and total performance scores.
- Dashboards expose totals, trends, fuel use, incident trends, and rankings.

## Non-Functional Requirements

- Secure password hashing, input validation, rate limiting, secure headers, and role-based permissions.
- PostgreSQL-compatible normalized schema.
- Responsive frontend for mobile, tablet, and desktop.
- Render deployment support with environment secrets.
