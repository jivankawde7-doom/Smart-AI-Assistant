
from services.gmail_services import save_reply_as_draft

draft = save_reply_as_draft(
    to_email="skg42754@gmail.com",
    subject="SmartMail AI Test",
    reply_body="Hello! This is a test draft from SmartMail AI."
)

print("Draft created successfully!")
print("Draft ID:", draft["id"])
