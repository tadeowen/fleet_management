from datetime import timedelta
from decimal import Decimal

from django.test import TestCase
from django.utils import timezone

from apps.drivers.models import Driver
from apps.incidents.models import Incident
from apps.trips.models import Trip
from apps.vehicles.models import Vehicle

from .services import evaluate_driver


class EvaluationServiceTests(TestCase):
    def setUp(self):
        self.driver = Driver.objects.create(
            driver_id='DRV-001',
            full_name='Amina Otieno',
            gender=Driver.Gender.FEMALE,
            national_id='ID-001',
            license_number='LIC-001',
            license_expiry_date=timezone.now().date() + timedelta(days=365),
            phone_number='+254700000001',
            email='amina@example.com',
        )
        self.vehicle = Vehicle.objects.create(
            vehicle_id='VEH-001',
            registration_number='KDA 001A',
            vehicle_type='Bus',
            model='Coaster',
            manufacturer='Toyota',
            fuel_type=Vehicle.FuelType.DIESEL,
            capacity=33,
            insurance_expiry=timezone.now().date() + timedelta(days=365),
        )

    def test_evaluate_driver_calculates_weighted_score_and_recommendations(self):
        start = timezone.now() - timedelta(hours=3)
        Trip.objects.create(
            trip_id='TRIP-001',
            driver=self.driver,
            vehicle=self.vehicle,
            route='Campus A - Campus B',
            distance_km=Decimal('80.00'),
            start_time=start,
            scheduled_arrival=start + timedelta(hours=2),
            end_time=start + timedelta(hours=2, minutes=45),
            fuel_consumed_litres=Decimal('20.00'),
            average_speed_kph=Decimal('45.00'),
            customer_rating=Decimal('3.00'),
            status=Trip.Status.COMPLETED,
        )
        Incident.objects.create(
            incident_id='INC-001',
            driver=self.driver,
            vehicle=self.vehicle,
            incident_type=Incident.IncidentType.SPEEDING,
            description='Exceeded posted speed limit.',
            severity=Incident.Severity.HIGH,
            date=timezone.now(),
        )

        evaluation = evaluate_driver(self.driver)

        self.assertEqual(float(evaluation.safety_score), 75.0)
        self.assertLess(float(evaluation.punctuality_score), 1)
        self.assertGreaterEqual(evaluation.recommendations.count(), 2)
