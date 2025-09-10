from typing import List

from service.domain.service.processor.rule.dto.rule_condition import RuleCondition


class RuleDefinition:
    def __init__(self, conditions: List[RuleCondition], predicate: str, actions: List[str]):
        self.conditions = conditions
        self.predicate = predicate  # "All" or "Any"
        self.actions = actions