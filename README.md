# Automated Job Tracker
Scans your Gmail for job application emails and automatically updates a Google Sheet with company, role, status, and notes. Uses Gemini AI for extraction and conversion to JSON format. This is mainly for my personal use.
## How it works
1. Fetches emails from the last 24 hours via the Gmail API
2. Filters for job-related emails
3. Sends each email to Gemini 2.5 Flash to extract structured data
4. Updates existing entries or adds new ones in the Google spreadsheet
## Setup
### 1. Clone and install dependencies
```bash
git clone https://github.com/your-username/automated-job-tracker
cd automated-job-tracker
uv sync
```
### 2. Get a Gemini API key
1. Go to https://aistudio.google.com/app/apikey
2. Click **Create API key**
3. Copy the key
### 3. Set up Google Cloud
1. Go to https://console.cloud.google.com and create a new project
2. Enable the **Gmail API** and **Google Sheets API**
3. Go to **OAuth consent screen** → External → add your email as a test user
4. Go to **Credentials** → Create OAuth client ID → Desktop app → Download JSON
5. Rename the downloaded file to `credentials.json` and place it in the project root
### 4. Create your Google Sheet
1. Create a new Google Sheet at https://sheets.google.com
2. Copy the Sheet ID from the URL: `https://docs.google.com/spreadsheets/d/YOUR_ID_HERE/edit`
### 5. Configure environment variables
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_api_key
SPREADSHEET_ID=your_google_sheet_id
SHEETNAME=your_sheetname
```
### 6. Create your prompt
Create a `prompt.txt` file in the project root. This is your Gemini extraction prompt and is gitignored so you can customize it freely. It must end with `{emails}` so the script can inject the email data. Use `prompt.example.txt` as a reference for the expected format.

### 7. Run it
```bash
uv run python main.py
```
The first time you run it, a browser window will open asking you to log in with Google and grant Gmail and Sheets permissions. After that, `token.json` is saved and you won't need to log in again.

> **WSL users:** The browser won't open automatically. The script will print a URL in the terminal, open it in your Windows browser, log in.

## Sheet structure
| Company | Role | Status | Date Added | Notes |
|---|---|---|---|---|
| Google | SWE Intern | Applied | 2026-05-17 | Application confirmed |

The Status column is a dropdown with these options: `Applied`, `OA`, `Phone Screen`, `Technical Interview`, `Final Round`, `Offer`, `Rejected`, `Withdrawn`, `Ghosted` depending on your prompt 
## Files
| File | Purpose |
|---|---|
| `main.py` | Entry point, wires everything together |
| `gmail_fetch.py` | Gmail auth and email fetching |
| `google_auth.py` | Handles Google OAuth credentials and token management |
| `sheets_write.py` | Google Sheets read/write |
| `prompt.example.txt` | Example prompt template |
| `pyproject.toml` | Project dependencies |
| `uv.lock` | Locked dependency versions |
## What to never commit
Make sure your `.gitignore` includes:
```
.env
credentials.json
token.json
prompt.txt
.venv/
__pycache__/
```