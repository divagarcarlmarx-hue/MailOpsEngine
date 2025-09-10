from service.domain.service.processor.rule.action.rule_action import ActionHandler


class GmailMarkAsReadAction(ActionHandler):
    def execute(self, email, gmail_service) -> None:
        gmail_service.users().messages().modify(
            userId="me", id=email.id,
            body={"removeLabelIds": ["UNREAD"]}
        ).execute()
