from service.domain.service.collector.specification.specifications import QuerySpecification


class GmailUnreadSpec(QuerySpecification):
    def to_query(self) -> str:
        return "is:unread"