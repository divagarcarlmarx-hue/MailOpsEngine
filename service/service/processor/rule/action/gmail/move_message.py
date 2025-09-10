from service.domain.service.processor.rule.action.rule_action import ActionHandler


class GmailMoveMessageAction(ActionHandler):
    def execute(self, email, gmail_service) -> None:
        label_name = getattr(email, "target_label", None)
        if not label_name:
            raise ValueError("Email must have target_label for move action")

        # 1. Fetch all labels
        results = gmail_service.users().labels().list(userId="me").execute()
        labels = results.get("labels", [])

        # 2. Find labelId for given label_name
        label_id = None
        for lbl in labels:
            if lbl["name"].lower() == label_name.lower():
                label_id = lbl["id"]
                break

        if not label_id:
            raise ValueError(f"Label '{label_name}' not found in Gmail account")

        # 3. Move the message (remove INBOX, add target label)
        gmail_service.users().messages().modify(
            userId="me",
            id=email.id,
            body={
                "removeLabelIds": ["INBOX"],
                "addLabelIds": [label_id]
            }
        ).execute()

