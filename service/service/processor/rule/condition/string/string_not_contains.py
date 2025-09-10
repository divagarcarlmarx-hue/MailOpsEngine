from service.domain.service.processor.rule.condition.rule_condition import ConditionEvaluator


class StringNotContainsCondition(ConditionEvaluator):
    def evaluate(self, field_value: str, expected_value: str) -> bool:
        if field_value is None:
            return True
        return expected_value.lower() not in str(field_value).lower()
