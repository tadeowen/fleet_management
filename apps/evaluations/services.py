from datetime import timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from django.db.models import Avg, Count, Sum, F
from django.utils import timezone

from apps.incidents.models import Incident
from apps.recommendations.models import Recommendation
from apps.recommendations.engine import get_engine
from apps.notifications.models import Notification
from apps.trips.models import Trip

from .models import Evaluation


WEIGHTS = {
    'safety_score': Decimal('0.30'),
    'punctuality_score': Decimal('0.25'),
    'fuel_efficiency_score': Decimal('0.20'),
    'attendance_score': Decimal('0.15'),
    'customer_satisfaction_score': Decimal('0.10'),
}

SEVERITY_PENALTIES = {
    Incident.Severity.LOW: Decimal('5'),
    Incident.Severity.MEDIUM: Decimal('12'),
    Incident.Severity.HIGH: Decimal('25'),
    Incident.Severity.CRITICAL: Decimal('45'),
}


def _clamp_decimal(value: Decimal) -> Decimal:
    """Clamp a numeric value to the 0-100 range and round to 2 decimals."""
    try:
        dec = Decimal(value)
    except (InvalidOperation, TypeError):
        dec = Decimal('0')
    if dec < 0:
        dec = Decimal('0')
    if dec > 100:
        dec = Decimal('100')
    return dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def evaluate_driver(driver, days=30):
    """Evaluate a driver's performance over the past `days` days and store an Evaluation."""
    today = timezone.now().date()
    start = today - timedelta(days=days - 1)
    trips = Trip.objects.filter(driver=driver, start_time__date__gte=start, start_time__date__lte=today)
    incidents = Incident.objects.filter(driver=driver, date__date__gte=start, date__date__lte=today)

    # Safety: penalties from incidents
    incident_penalty = sum((SEVERITY_PENALTIES.get(item.severity, Decimal('0')) for item in incidents), Decimal('0'))
    safety_score = _clamp_decimal(Decimal('100') - incident_penalty)

    # Attendance: completed trips vs total trips
    completed_qs = trips.filter(status=Trip.Status.COMPLETED)
    trip_count = trips.count()
    completed_count = completed_qs.count()
    attendance_score = _clamp_decimal((Decimal(completed_count) / Decimal(trip_count) * Decimal('100')) if trip_count else Decimal('100'))

    # Punctuality: proportion of completed trips that arrived on time
    on_time_qs = completed_qs.exclude(scheduled_arrival__isnull=True).filter(end_time__lte=F('scheduled_arrival'))
    punctuality_score = _clamp_decimal((Decimal(on_time_qs.count()) / Decimal(completed_count) * Decimal('100')) if completed_count else Decimal('100'))

    # Fuel efficiency: km per litre relative to baseline (assume baseline 8 km/l)
    totals = completed_qs.aggregate(distance=Sum('distance_km'), fuel=Sum('fuel_consumed_litres'), rating=Avg('customer_rating'))
    distance = totals.get('distance') or Decimal('0')
    fuel = totals.get('fuel') or Decimal('0')
    baseline_kpl = Decimal('8.0')
    km_per_litre = (Decimal(distance) / Decimal(fuel)) if fuel and fuel != 0 else baseline_kpl
    fuel_efficiency_score = _clamp_decimal((km_per_litre / baseline_kpl) * Decimal('100'))

    # Customer satisfaction: normalize rating (assume 5 is max)
    avg_rating = totals.get('rating') or Decimal('5.0')
    customer_satisfaction_score = _clamp_decimal((Decimal(avg_rating) / Decimal('5.0')) * Decimal('100'))

    score_map = {
        'safety_score': safety_score,
        'punctuality_score': punctuality_score,
        'fuel_efficiency_score': fuel_efficiency_score,
        'attendance_score': attendance_score,
        'customer_satisfaction_score': customer_satisfaction_score,
    }

    # Weighted performance score
    weighted = sum((score_map[key] * WEIGHTS[key] for key in WEIGHTS), Decimal('0'))
    performance_score = _clamp_decimal(weighted)

    previous = Evaluation.objects.filter(driver=driver).order_by('-period_end').first()
    previous_score = Decimal(previous.performance_score) if previous else None
    if previous_score is not None and performance_score > previous_score + Decimal('3'):
        trend = 'improving'
    elif previous_score is not None and performance_score < previous_score - Decimal('3'):
        trend = 'declining'
    else:
        trend = 'stable'

    evaluation, _ = Evaluation.objects.update_or_create(
        driver=driver,
        period_start=start,
        period_end=today,
        defaults={**score_map, 'performance_score': performance_score, 'trend': trend},
    )
    generate_recommendations(evaluation)
    return evaluation


def generate_recommendations(evaluation):
    """Generate recommendations using the engine and persist them.

    Also creates in-app notifications for drivers with user accounts.
    """
    engine = get_engine()
    recs = engine.generate(evaluation)
    created = []
    for rec in recs:
        category = rec.get('category')
        message = rec.get('message')
        priority = rec.get('priority', 'MEDIUM')
        recommendation, _ = Recommendation.objects.get_or_create(
            driver=evaluation.driver,
            evaluation=evaluation,
            category=category,
            defaults={'message': message, 'priority': priority},
        )
        created.append(recommendation)
        # create notification if driver has associated user
        try:
            if evaluation.driver.user:
                Notification.objects.create(
                    recipient=evaluation.driver.user,
                    notification_type=Notification.NotificationType.NEW_EVALUATION,
                    title='New Recommendation',
                    message=message,
                )
        except Exception:
            # don't block recommendation creation on notification errors
            continue
    return created


def ranking_queryset():
    """Return evaluations ordered for ranking purposes."""
    return Evaluation.objects.select_related('driver').order_by('-period_end', '-performance_score')
