from typing import List

from service.domain.service.collector.specification.specifications import QuerySpecification


class GmailQueryBuilder:
    """Build Gmail query string from specifications"""

    def __init__(self):
        self.specs: List[QuerySpecification] = []

    def add(self, spec: QuerySpecification):
        self.specs.append(spec)
        return self

    def build(self) -> str:
        return " ".join(spec.to_query() for spec in self.specs)
