from typing import List

from service.domain.dto.email_dto import EmailDTO
from service.domain.service.collector.provider.email_service_provider import EmailServiceProvider
from service.service.collector.authentication.gmail_authentication import authenticate_gmail


class GmailAPIServiceProvider(EmailServiceProvider):
    """Concrete Gmail API service"""

    def __init__(self):
        self.service = authenticate_gmail()

    def fetch_emails(self, query: str) -> List[EmailDTO]:
        emails = []
        page_token = None

        while True:
            results = self.service.users().messages().list(
                userId="me",
                labelIds=["INBOX"],
                q=query,
                maxResults=100,
                pageToken=page_token
            ).execute()

            messages = results.get("messages", [])
            if not messages:
                break

            for msg in messages:
                msg_data = self.service.users().messages().get(userId="me", id=msg["id"]).execute()
                headers = msg_data.get("payload", {}).get("headers", [])

                subject = next((h["value"] for h in headers if h["name"] == "Subject"), "No Subject")
                sender = next((h["value"] for h in headers if h["name"] == "From"), "")
                to = next((h["value"] for h in headers if h["name"] == "To"), "")
                cc = next((h["value"] for h in headers if h["name"] == "Cc"), "")
                received_date = next((h["value"].split(";")[-1].strip() for h in headers if h["name"] == "Received"), "Unknown Date")
                sent_date = next((h["value"] for h in headers if h["name"] == "Date"), "")
                snippet = msg_data.get("snippet", "")


                emails.append(EmailDTO(
                    id=msg["id"],
                    sender=sender,
                    to=to,
                    cc=cc,
                    subject=subject,
                    sent_date=sent_date,
                    received_date=received_date,
                    snippet=snippet
                ))

            page_token = results.get("nextPageToken")
            if not page_token:
                break

        return emails
