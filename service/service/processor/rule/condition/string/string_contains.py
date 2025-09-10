from service.domain.service.processor.rule.condition.rule_condition import ConditionEvaluator

#@register_condition("contains", "string")
class StringContainsCondition(ConditionEvaluator):
    def evaluate(self, field_value: str, expected_value: str) -> bool:
        if field_value is None:
            return False
        return expected_value.lower() in str(field_value).lower()
