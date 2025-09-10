import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from service.service.common.path_utils import BASE_DIR, RESOURCE_DIR

SCOPES = ['https://www.googleapis.com/auth/gmail.modify',
          "https://www.googleapis.com/auth/gmail.labels"]

def authenticate_gmail():
    """Authenticate and return Gmail API service instance"""
    creds = None

    token_path = os.path.join(BASE_DIR, "token.json")
    creds_path = os.path.join(RESOURCE_DIR, "credentials.json")

    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(creds_path, SCOPES)
            creds = flow.run_local_server(port=0)

        with open(token_path, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)
