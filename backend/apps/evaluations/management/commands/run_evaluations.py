from django.core.management.base import BaseCommand

from apps.drivers.models import Driver
from apps.evaluations.services import evaluate_driver


class Command(BaseCommand):
    help = 'Run evaluations for all drivers (default: last 30 days)'

    def add_arguments(self, parser):
        parser.add_argument('--days', type=int, default=30, help='Number of days to evaluate')

    def handle(self, *args, **options):
        days = options.get('days', 30)
        count = 0
        for driver in Driver.objects.all():
            evaluate_driver(driver, days=days)
            count += 1
        self.stdout.write(self.style.SUCCESS(f'Evaluated {count} drivers for the last {days} days'))
