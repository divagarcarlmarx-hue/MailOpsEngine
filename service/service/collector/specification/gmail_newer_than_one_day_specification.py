from service.domain.service.collector.specification.specifications import QuerySpecification


class GmailNewerThanOneDay(QuerySpecification):
    def to_query(self) -> str:
        return "newer_than:1d"