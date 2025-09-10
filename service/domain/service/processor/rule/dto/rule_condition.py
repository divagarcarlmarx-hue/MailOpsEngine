from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class RuleCondition:
    field: str       # e.g. "From", "Subject", "ReceivedDate"
    predicate: str   # e.g. "Contains", "GreaterThanDays"
    value: Any       # e.g. "example.com", 7