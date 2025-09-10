from datetime import datetime, timedelta

from service.domain.service.processor.rule.condition.rule_condition import ConditionEvaluator


class DateLessThanCondition(ConditionEvaluator):
    """
    Evaluates if email's received_date is within N days/months.
    Example: {"predicate": "less than", "type": "Date", "value": "7d"}
    """

    def evaluate(self, field_value: datetime, expected_value: str) -> bool:
        now = datetime.now(field_value.tzinfo) if field_value.tzinfo else datetime.now()

        if expected_value.endswith("d"):
            days = int(expected_value[:-1])
            cutoff = now - timedelta(days=days)
        elif expected_value.endswith("m"):
            months = int(expected_value[:-1])
            cutoff = now - timedelta(days=months * 30)  # approx months
        else:
            raise ValueError("Expected value must end with 'd' (days) or 'm' (months)")

        return field_value >= cutoff
