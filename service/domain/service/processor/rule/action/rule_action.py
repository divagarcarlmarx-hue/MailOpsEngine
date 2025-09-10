from abc import ABC, abstractmethod
from typing import Any, Dict, Type

from service.domain.entity.email import EmailEntity


class ActionHandler(ABC):
    """Interface for performing an action"""

    @abstractmethod
    def execute(self, email: EmailEntity, gmail_service) -> None:
        pass
