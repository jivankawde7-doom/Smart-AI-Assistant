from services.gmail_services import fetch_recent_emails

emails = fetch_recent_emails(5)

for email in emails:
    print("\nSubject:", email["subject"])
    print("Sender:", email["sender"])
    print("Date:", email["date"])
    print("Body:", email["body"][:200])
    print("-" * 50)