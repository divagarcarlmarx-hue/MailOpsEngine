from typing import Dict, Type

from service.domain.service.processor.rule.condition.rule_condition import ConditionEvaluator


class ConditionRegistry:
    """Centralized registry for all conditions"""

    _registry: Dict[str, Type[ConditionEvaluator]] = {}

    @classmethod
    def register(cls, name: str, data_type: str, evaluator_cls: Type[ConditionEvaluator]) -> None:
        """Register a condition"""
        key = f"{name.lower()}::{data_type.lower()}"
        cls._registry[key] = evaluator_cls

    @classmethod
    def get(cls, name: str, data_type: str) -> ConditionEvaluator:
        """Fetch a condition evaluator instance"""
        key = f"{name.lower()}::{data_type.lower()}"
        if key not in cls._registry:
            raise ValueError(
                f"Unknown condition: {name} for type {data_type}. "
                f"Registered: {list(cls._registry.keys())}"
            )
        return cls._registry[key]()

    @classmethod
    def list_registered(cls) -> Dict[str, Type[ConditionEvaluator]]:
        """Debugging / inspection"""
        return cls._registry.copy()