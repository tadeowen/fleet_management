"""Recommendation engine: rule-based rules with ML-ready hooks.

This module centralizes recommendation logic. It currently uses deterministic
rules but exposes a simple interface for replacing or extending with a
machine-learning model later.
"""
from decimal import Decimal
from typing import List, Dict


class RecommendationEngine:
    def __init__(self, config: Dict = None):
        self.config = config or {}

    def generate(self, evaluation) -> List[Dict]:
        """Generate recommendations for a given `evaluation`.

        Returns a list of dicts: {category, message, priority}
        """
        recs = []

        # Rule-based thresholds
        rules = [
            ('safety_score', Decimal('50'), 'Driver should attend defensive driving training.', 'HIGH'),
            ('punctuality_score', Decimal('60'), 'Improve arrival times to increase performance score.', 'MEDIUM'),
            ('fuel_efficiency_score', Decimal('60'), 'Reduce excessive acceleration, harsh braking, and idling.', 'MEDIUM'),
            ('attendance_score', Decimal('70'), 'Review attendance consistency and trip completion barriers.', 'MEDIUM'),
            ('customer_satisfaction_score', Decimal('70'), 'Provide customer service coaching for passenger and client interactions.', 'LOW'),
        ]

        for field, threshold, message, priority in rules:
            try:
                value = Decimal(getattr(evaluation, field) or 0)
            except Exception:
                value = Decimal('0')
            if value < threshold:
                recs.append({'category': field, 'message': message, 'priority': priority})

        # Composite suggestions
        # If both safety and punctuality are low, suggest combined coaching
        try:
            safety = Decimal(getattr(evaluation, 'safety_score') or 0)
            punctuality = Decimal(getattr(evaluation, 'punctuality_score') or 0)
            if safety < 60 and punctuality < 60:
                recs.append({'category': 'combined_training', 'message': 'Enroll driver in combined safety and punctuality improvement program.', 'priority': 'HIGH'})
        except Exception:
            pass

        # ML-ready hook: placeholder for future model predictions
        # Example: model_input = {...}; model.predict(model_input)

        return recs


def get_engine(config: Dict = None) -> RecommendationEngine:
    return RecommendationEngine(config=config)
