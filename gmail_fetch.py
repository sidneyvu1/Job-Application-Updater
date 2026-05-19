from google_auth import get_credentials
from datetime import datetime, timedelta
from googleapiclient.discovery import build

def get_headers(msg):
    headers = {h["name"]: h["value"] for h in msg["payload"]["headers"]}
    return headers.get("Subject", ""), headers.get("From", ""), headers.get("Date", "")
    
def get_recent_emails():
    emails = []
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y/%m/%d")

    service =  build("gmail", "v1", credentials=get_credentials())
    results = service.users().messages().list(userId="me", q=f"after:{yesterday}", maxResults=50).execute()    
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

