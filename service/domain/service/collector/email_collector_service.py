from abc import ABC
from typing import List

from service.domain.entity.email import EmailEntity
from service.domain.service.collector.specification.builder.query_builder import QueryBuilder
from service.infrastructure.repository.email_repository_impl import SQLiteEmailRepository


class EmailCollectorService(ABC):
    """Abstract orchestrator for fetching, adapting, filtering, and persisting emails"""

    def __init__(self, provider_service, adapter, query_builder: QueryBuilder):
        self.provider_service = provider_service
        self.adapter = adapter
        self.query_builder = query_builder
        self.db_repo = SQLiteEmailRepository()

    def get_all_emails(self) -> List[EmailEntity]:
        """Fetch unread emails for today, adapt them into entities, persist, and return"""

        dtos = self.provider_service.fetch_emails(self.query_builder.build())
        entities: List[EmailEntity] = [self.adapter.to_entity(dto) for dto in dtos]

        if entities:
            self.db_repo.save_emails(entities)

        return entities
