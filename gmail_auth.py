
import os
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials


SCOPES = [
   
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose"
]



def authenticate_gmail():

    creds = None

    token_path = "token.json"
    credentials_path = "credentials.json"

    # Check whether token exists
    if os.path.exists(token_path):

        try:
            if os.path.getsize(token_path) > 0:

                creds = Credentials.from_authorized_user_file(
                    token_path, SCOPES
                )

        except Exception as e:
            print("Invalid token found:", e)
            print("Generating new authentication...")

            creds = None

    # Refresh expired token
    if creds and creds.expired and creds.refresh_token:

        creds.refresh(Request())

    # Authenticate if necessary
    if not creds or not creds.valid:

        if not os.path.exists(credentials_path):
            raise FileNotFoundError(
                "credentials.json not found!"
            )

        flow = InstalledAppFlow.from_client_secrets_file(
            credentials_path,
            SCOPES
        )

        creds = flow.run_local_server(port=0)

    # Save token
    with open(token_path, "w") as token:
        token.write(creds.to_json())

    print("Gmail authentication successful!")

    return creds


if __name__ == "__main__":
    authenticate_gmail()
