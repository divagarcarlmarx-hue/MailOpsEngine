from service.domain.service.collector.email_collector_service import EmailCollectorService
from service.service.collector.adapter.gmail_adapter import GmailAdapter
from service.service.collector.provider.gmail_api_service_provider import GmailAPIServiceProvider
from service.service.collector.specification.builder.gmail_query_builder import GmailQueryBuilder
from service.service.collector.specification.gmail_newer_than_one_day_specification import GmailNewerThanOneDay
from service.service.collector.specification.gmail_unread_specification import GmailUnreadSpec

class GmailEmailCollectorService(EmailCollectorService):
    """Application orchestrator: fetch, map, filter, persist"""

    def __init__(self):
        super().__init__(
            provider_service=GmailAPIServiceProvider(),
            adapter=GmailAdapter(),
            query_builder=(
                GmailQueryBuilder()
                .add(GmailUnreadSpec())
                .add(GmailNewerThanOneDay())
            )
        )
