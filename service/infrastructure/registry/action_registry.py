from typing import Dict, Type

from service.domain.service.processor.rule.action.rule_action import ActionHandler


class ActionRegistry:
    """Centralized registry for all actions"""

    _registry: Dict[str, Type[ActionHandler]] = {}

    @classmethod
    def register(cls, name: str, handler_cls: Type[ActionHandler]) -> None:
        """Register an action handler"""
        cls._registry[name.lower()] = handler_cls

    @classmethod
    def get(cls, name: str) -> ActionHandler:
        """Fetch an action handler instance"""
        key = name.lower()
        if key not in cls._registry:
            raise ValueError(
                f"Unknown action: {name}. Registered: {list(cls._registry.keys())}"
            )
        return cls._registry[key]()

    @classmethod
    def list_registered(cls) -> Dict[str, Type[ActionHandler]]:
        """Debugging / inspection"""
        return cls._registry.copy()