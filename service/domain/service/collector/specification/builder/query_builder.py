from typing import List
from abc import ABC, abstractmethod

from service.domain.service.collector.specification.specifications import QuerySpecification


class QueryBuilder(ABC):
    """Query strings from specifications"""

    def __init__(self):
        self.specs: List[QuerySpecification] = []

    def add(self, spec: QuerySpecification):
        """Add a specification to the query builder"""
        self.specs.append(spec)
        return self

    @abstractmethod
    def build(self) -> str:
        """Build query string from specifications"""
        pass