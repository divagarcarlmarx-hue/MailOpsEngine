from datetime import timedelta, date

from service.domain.service.collector.specification.specifications import QuerySpecification

class GmailTodaySpec(QuerySpecification):
    def to_query(self) -> str:
        today = date.today()
        tomorrow = today + timedelta(days=1)

        return f"after:{today.strftime('%Y/%m/%d')} before:{tomorrow.strftime('%Y/%m/%d')}"