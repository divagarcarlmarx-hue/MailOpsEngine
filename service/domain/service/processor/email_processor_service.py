from abc import ABC, abstractmethod

class EmailProcessorService(ABC):
    """Email processor service contract"""

    @abstractmethod
    def process(self) -> None:
        """Process a list of emails against configured rules"""
        pass