from google_auth import get_credentials
from datetime import datetime, timedelta
from googleapiclient.discovery import build
import sys

def get_headers(msg):
    headers = {h["name"]: h["value"] for h in msg["payload"]["headers"]}
    return headers.get("Subject", ""), headers.get("From", ""), headers.get("Date", "")
    
def get_recent_emails():
    emails = []

    try:
        creds = get_credentials()
        if not creds:
            raise Exception("Failed to retrieve valid credentials.")
            
        service = build("gmail", "v1", credentials=creds)
    
    except Exception as e:
        print(f"Auth failed: {e}")
        sys.exit(1) 
    #mxResults can be changed based on how many emails you want to read
    results = service.users().messages().list(userId="me", maxResults=25).execute()    
    messages = results.get("messages", [])

    for message in messages:
        msg = service.users().messages().get(userId="me", id=message["id"], format="full").execute()
        subject, sender, date = get_headers(msg)
        emails.append({
            "subject": subject,
            "sender": sender,
            "snippet": msg["snippet"],
            "date": date
        })
    
    return emails

