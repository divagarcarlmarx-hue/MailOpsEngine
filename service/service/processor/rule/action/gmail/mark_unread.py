from service.domain.service.processor.rule.action.rule_action import ActionHandler


class GmailMarkAsUnreadAction(ActionHandler):
    """Action: mark email as unread in Gmail"""

    def execute(self, email, gmail_service) -> None:
        gmail_service.users().messages().modify(
            userId="me",
            id=email.id,
            body={"addLabelIds": ["UNREAD"]}
        ).execute()
