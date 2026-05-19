import requests
import json
from dotenv import load_dotenv
import os
from gmail_fetch import get_recent_emails
from sheets_write import upsert_row

load_dotenv()

key=os.getenv("GEMINI_API_KEY")
url=f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={key}" 

emails = get_recent_emails()
prompt = ""
with open("prompt.txt", "r") as f:
    prompt = f.read()

prompt = prompt.format(emails=emails)

body = {
    "contents": [
        {
            "parts": [
                {"text": prompt}
            ]
        }
    ]
}

res = requests.post(url, json=body)

data = res.json()
reply = data["candidates"][0]["content"]["parts"][0]["text"]
job_updates = json.loads(reply)

for upd in job_updates:
    upsert_row(upd)