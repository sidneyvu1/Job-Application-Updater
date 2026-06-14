import json
from google import genai
from dotenv import load_dotenv
from gmail_fetch import get_recent_emails
from sheets_write import upsert_row

load_dotenv()
client = genai.Client()

def main():
    emails = get_recent_emails()

    with open("prompt.txt", "r") as f:
        prompt = f.read()

    prompt = prompt.format(emails=emails)

    res = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=prompt 
    )

    data = res.text
    try:
        job_updates = json.loads(data)
    except:
        print(f"Conversion to a json obect failed: \n Data: {data}")
    # print(data)
    # print(res.usage_metadata)

    for upd in job_updates:
        upsert_row(upd)

if __name__ == "__main__":
    main()