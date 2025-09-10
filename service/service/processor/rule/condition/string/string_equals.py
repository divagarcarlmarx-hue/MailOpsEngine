from service.domain.service.processor.rule.condition.rule_condition import ConditionEvaluator


class StringEqualsCondition(ConditionEvaluator):
    def evaluate(self, field_value: str, expected_value: str) -> bool:
        if field_value is None:
            return False
        return str(field_value).strip().lower() == expected_value.strip().lower()
