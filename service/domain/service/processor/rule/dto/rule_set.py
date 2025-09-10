from dataclasses import dataclass
from typing import List, Dict, Any

from service.domain.service.processor.rule.dto.rule_condition import RuleCondition


@dataclass
class RuleSet:
    predicate: str             # "All" or "Any"
    rules: List[RuleCondition] # List of conditions
    actions: List[Dict[str, Any]] # Actions to take