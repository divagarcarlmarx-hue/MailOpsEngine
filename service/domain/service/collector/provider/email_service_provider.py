from abc import ABC, abstractmethod
from typing import List

from service.domain.dto.email_dto import EmailDTO


class EmailServiceProvider(ABC):
    """Domain service interface for email fetching"""

    @abstractmethod
    def fetch_emails(self, query: str) -> List[EmailDTO]:
        pass
