from abc import ABC, abstractmethod
from typing import Any, Dict, Type


class ConditionEvaluator(ABC):
    """Interface for evaluating a condition"""

    @abstractmethod
    def evaluate(self, field_value: Any, expected_value: str) -> bool:
        pass