import gspread
from google.oauth2.service_account import Credentials
from config import SHEET_NAME


def connect_sheets():
    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = Credentials.from_service_account_file(
        "credentials.json",
        scopes=scopes
    )

    return gspread.authorize(creds)


def export_to_sheet(leads):
    client = connect_sheets()
    sheet = client.open(SHEET_NAME).sheet1

    sheet.clear()

    rows = [["Username", "Followers", "Bio", "Profile URL", "Source"]]

    for lead in leads:
        rows.append([
            lead["username"],
            lead["followers"],
            lead["bio"],
            lead["profile_url"],
            lead["source"]
        ])

    sheet.update("A1", rows)