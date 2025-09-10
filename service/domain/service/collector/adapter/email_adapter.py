from abc import ABC, abstractmethod
from typing import Optional
from tzlocal import get_localzone

from service.domain.dto.email_dto import EmailDTO
from service.domain.entity.email import EmailEntity


class EmailAdapter(ABC):
    """Abstract Adapter: Defines contract for DTO -> Entity conversion"""

    def __init__(self):
        # All adapters share local timezone handling
        self.local_tz = get_localzone()

    @abstractmethod
    def to_entity(self, dto: EmailDTO) -> Optional[EmailEntity]:
        """
        Convert a provider-specific EmailDTO to EmailEntity.
        Must be implemented by concrete adapters.
        """
        pass
