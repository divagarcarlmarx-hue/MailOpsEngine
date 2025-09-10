from abc import ABC, abstractmethod
from typing import List
from service.domain.entity.email import EmailEntity


class EmailRepository(ABC):
    """Abstract for persistence layer"""

    @abstractmethod
    def save_emails(self, emails: List[EmailEntity]):
        pass

    @abstractmethod
    def get_all_emails(self) -> List[EmailEntity]:
        pass

    @abstractmethod
    def get_emails_collected_today(self) -> List[EmailEntity]:
        pass

    @abstractmethod
    def mark_as_processed(self, ids: List[str]):
        pass