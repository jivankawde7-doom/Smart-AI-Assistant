import base64
from bs4 import BeautifulSoup
from googleapiclient.discovery import build
from gmail_auth import authenticate_gmail
from email.mime.text import MIMEText
from email.utils import parseaddr
from email.mime.text import MIMEText
from email.utils import parseaddr



def get_gmail_service():
    creds = authenticate_gmail()
    return build("gmail", "v1", credentials=creds)


def decode_email_body(data):
    decoded = base64.urlsafe_b64decode(
        data + "=" * (-len(data) % 4)
    )
    return decoded.decode("utf-8", errors="replace")


def extract_email_body(payload):
    plain_parts = []
    html_parts = []

    def collect_parts(part):
        mime_type = part.get("mimeType", "")
        body_data = part.get("body", {}).get("data")

        if body_data:
            content = decode_email_body(body_data)

            if mime_type == "text/plain":
                plain_parts.append(content)

            elif mime_type == "text/html":
                html_parts.append(content)

        for child in part.get("parts", []):
            collect_parts(child)

    collect_parts(payload)

    if plain_parts:
        return "\n".join(plain_parts).strip()

    if html_parts:
        html = "\n".join(html_parts)
        soup = BeautifulSoup(html, "html.parser")
        return soup.get_text(separator="\n").strip()

    return "No readable message body found."


def fetch_recent_emails(max_results=10):
    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    emails = []

    for message in messages:
        msg = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        payload = msg.get("payload", {})
        headers = payload.get("headers", [])

        header_map = {
            header["name"].lower(): header["value"]
            for header in headers
        }

        body = extract_email_body(payload)

        emails.append({
            "id": msg["id"],
            "thread_id": msg.get("threadId"),
            "sender": header_map.get("from", "Unknown sender"),
            "subject": header_map.get("subject", "No subject"),
            "date": header_map.get("date", "Unknown date"),
            "body": body,
            "snippet": msg.get("snippet", "")
        })

    return emails


def save_reply_as_draft(
    to_email,
    subject,
    reply_body,
    thread_id=None
):
    # Validate recipient
    name, email_address = parseaddr(to_email)

    if not email_address or "@" not in email_address:
        raise ValueError("Invalid recipient email address.")

    service = get_gmail_service()

    # Prepare email
    message = MIMEText(reply_body, "plain", "utf-8")
    message["to"] = email_address

    if not subject.lower().startswith("re:"):
        subject = f"Re: {subject}"

    message["subject"] = subject

    # Encode message for Gmail API
    raw_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode("utf-8")

    message_body = {
        "message": {
            "raw": raw_message
        }
    }

    if thread_id:
        message_body["message"]["threadId"] = thread_id

    # Create Gmail draft
    draft = service.users().drafts().create(
        userId="me",
        body=message_body
    ).execute()

    return draft


def send_reply(
    to_email,
    subject,
    reply_body,
    thread_id=None
):
    # Validate recipient
    name, email_address = parseaddr(to_email)

    if not email_address or "@" not in email_address:
        raise ValueError("Invalid recipient email address.")

    if not reply_body.strip():
        raise ValueError("Email body cannot be empty.")

    service = get_gmail_service()

    # Prepare email
    message = MIMEText(reply_body, "plain", "utf-8")
    message["to"] = email_address

    if not subject.lower().startswith("re:"):
        subject = f"Re: {subject}"

    message["subject"] = subject

    # Encode email
    raw_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode("utf-8")

    message_body = {
        "raw": raw_message
    }

    if thread_id:
        message_body["threadId"] = thread_id

    # Send through Gmail API
    sent_message = service.users().messages().send(
        userId="me",
        body=message_body
    ).execute()

    return sent_message
