from google_auth import get_credentials
from googleapiclient.discovery import build
from rapidfuzz import fuzz
import os
from dotenv import load_dotenv

load_dotenv()

spreadsheet_id = os.getenv("SPREADSHEET_ID")
sheetname = os.getenv("SHEETNAME")


def get_all_rows(sheets):
    result = sheets.spreadsheets().values().get(
        spreadsheetId=spreadsheet_id,
        range=sheetname
    ).execute()
    return result.get("values", [])


def find_matching_row(rows, company, role):
    for i, row in enumerate(rows):
        row += [""] * (5 - len(row))
        company_score = fuzz.ratio(company.lower(), row[0].strip().lower())
        role_score = fuzz.ratio(role.lower(), row[1].strip().lower())
        if company_score > 85 and role_score > 85:
            return i
    return None


def upsert_row(job):
    date = job.get("date", "")
    sheets = build("sheets", "v4", credentials=get_credentials())
    rows = get_all_rows(sheets)
    company = (job.get("company") or "").strip()
    role = (job.get("role") or "").strip()
    match_index = find_matching_row(rows, company, role)
    if match_index is not None:
        sheet_row = match_index + 2
        sheets.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id,
            range=f"{sheetname}!C{sheet_row}:E{sheet_row}",
            valueInputOption="RAW",
            body={"values": [[job.get("status", ""), date, job.get("notes", "")]]}
        ).execute()
        print(f"Updated: {job['company']} — {job['role']}")
    else:
        sheets.spreadsheets().values().append(
            spreadsheetId=spreadsheet_id,
            range=sheetname,
            valueInputOption="RAW",
            insertDataOption="INSERT_ROWS",
            body={"values": [[
                job.get("company", ""),
                job.get("role", ""),
                job.get("status", ""),
                date,
                job.get("notes", "")
            ]]}
        ).execute()
        print(f"Added: {job['company']} — {job['role']}")