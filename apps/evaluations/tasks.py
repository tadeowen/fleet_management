from celery import shared_task
from django.utils import timezone

from apps.drivers.models import Driver
from apps.evaluations.services import evaluate_driver
from apps.notifications.models import Notification


@shared_task(bind=True)
def evaluate_all_drivers(self, days=30):
    """Evaluate all active drivers and create low-performance notifications."""
    results = []
    today = timezone.now().date()
    for driver in Driver.objects.filter(status=Driver.Status.ACTIVE):
        evaluation = evaluate_driver(driver, days=days)
        results.append({'driver_id': driver.id, 'score': float(evaluation.performance_score)})
        # Create a notification for low performance
        try:
            if float(evaluation.performance_score) < 50 and driver.user:
                Notification.objects.create(
                    recipient=driver.user,
                    notification_type=Notification.NotificationType.LOW_PERFORMANCE,
                    title='Low Performance Alert',
                    message=f'Driver {driver.full_name} scored {evaluation.performance_score} on {today}.',
                )
        except Exception:
            # Ensure task continues even if notification creation fails
            continue
    return results
