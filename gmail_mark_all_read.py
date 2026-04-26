"""
Gmail – Mark All Messages as Read
===================================
Requirements:
  pip install google-auth google-auth-oauthlib google-api-python-client

Setup (one-time):
  1. Google Cloud Console: https://console.cloud.google.com
  2. Create a new project (or select an existing one)
  3. Enable the Gmail API
  4. Create an OAuth 2.0 Client ID (type: Desktop application)
  5. Download credentials.json and place it in the same folder as this script
"""

import os
import json
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]
CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"


def authenticate():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, "w") as f:
            f.write(creds.to_json())
    return creds


def get_unread_message_ids(service):
    """Fetch all unread message IDs (paginated)."""
    ids = []
    page_token = None
    print("Searching for unread messages...")

    while True:
        kwargs = {
            "userId": "me",
            "q": "is:unread",
            "maxResults": 500,
        }
        if page_token:
            kwargs["pageToken"] = page_token

        response = service.users().messages().list(**kwargs).execute()
        messages = response.get("messages", [])
        ids.extend([m["id"] for m in messages])

        page_token = response.get("nextPageToken")
        print(f"  {len(ids)} found...", end="\r")
        if not page_token:
            break

    print(f"\nTotal: {len(ids)} unread messages.")
    return ids


def mark_as_read_batch(service, message_ids):
    """Mark messages as read in batches of 1000."""
    total = len(message_ids)
    batch_size = 1000
    marked = 0

    for i in range(0, total, batch_size):
        chunk = message_ids[i:i + batch_size]
        service.users().messages().batchModify(
            userId="me",
            body={
                "ids": chunk,
                "removeLabelIds": ["UNREAD"],
            }
        ).execute()
        marked += len(chunk)
        pct = int(marked / total * 100)
        bar = "█" * (pct // 5) + "░" * (20 - pct // 5)
        print(f"  [{bar}] {pct}% ({marked}/{total})", end="\r")

    print(f"\nDone! {marked} messages marked as read.")


def main():
    print("=== Gmail – Mark All as Read ===\n")
    creds = authenticate()
    service = build("gmail", "v1", credentials=creds)

    ids = get_unread_message_ids(service)

    if not ids:
        print("No unread messages found.")
        return

    confirm = input(f"\nMark {len(ids)} messages as read? [y/N] ").strip().lower()
    if confirm != "y":
        print("Aborted.")
        return

    mark_as_read_batch(service, ids)


if __name__ == "__main__":
    main()
