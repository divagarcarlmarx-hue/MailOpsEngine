from service.service.collector.gmail_email_collector_service import GmailEmailCollectorService

def run_print_collected_emails():
    collector_service = GmailEmailCollectorService()
    emails = collector_service.get_all_emails()
    if not emails:
        print("No unread emails today.")
    else:
        print(f"📩 {len(emails)} unread emails today:")
        for idx, email in enumerate(emails, 1):
            print(f"\n--- Email {idx} ---")
            print(f"From        : {email.sender}")
            print(f"To          : {email.to}")
            print(f"Cc          : {email.cc}")
            print(f"Subject     : {email.subject}")
            print(f"Sent Date   : {email.sent_date}")
            print(f"Received    : {email.received_date}")
            print(f"Snippet     : {email.snippet[:200]}")  # limit snippet length

if __name__ == "__main__":

    run_print_collected_emails()