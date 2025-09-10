from typing import Optional
from email.utils import parsedate_to_datetime

from service.domain.dto.email_dto import EmailDTO
from service.domain.entity.email import EmailEntity
from service.domain.service.collector.adapter.email_adapter import EmailAdapter


class GmailAdapter(EmailAdapter):
    """Adapter: Gmail DTO -> EmailEntity"""

    def to_entity(self, dto: EmailDTO) -> Optional[EmailEntity]:
        try:
            # Parse RFC 2822 date (with original tzinfo)
            parsed_sent_date = parsedate_to_datetime(dto.sent_date).astimezone(self.local_tz)
            parsed_received_date = parsedate_to_datetime(dto.received_date).astimezone(self.local_tz)

            # Normalize to server local timezone (inherited from abstract class)
            received_local_date = parsed_received_date.astimezone(self.local_tz)
            sent_local_date = parsed_sent_date.astimezone(self.local_tz)
        except Exception:
            return None

        return EmailEntity(
            id=dto.id,
            sender=dto.sender,
            to=dto.to,
            cc=dto.cc,
            subject=dto.subject,
            sent_date=sent_local_date,
            received_date=received_local_date,
            snippet=dto.snippet,
        )
