from abc import ABC, abstractmethod

class QuerySpecification(ABC):
    @abstractmethod
    def to_query(self) -> str:
        pass