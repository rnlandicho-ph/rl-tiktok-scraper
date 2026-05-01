import streamlit as st
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
from config import SHEET_NAME

def load_data():
    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = Credentials.from_service_account_file(
        "credentials.json",
        scopes=scopes
    )

    client = gspread.authorize(creds)
    sheet = client.open(SHEET_NAME).sheet1

    data = sheet.get_all_records()
    return pd.DataFrame(data)

st.set_page_config(page_title="TikTok Lead Dashboard", layout="wide")

st.title("TikTok Lead Generation Dashboard")

st.markdown("Live data from Google Sheets")

df = load_data()

st.sidebar.header("Filters")

min_followers = st.sidebar.slider("Minimum Followers", 0, 100000, 5000)

filtered_df = df[df["Followers"] >= min_followers]

col1, col2 = st.columns(2)

col1.metric("Total Leads", len(df))
col2.metric("Filtered Leads", len(filtered_df))

st.dataframe(filtered_df, use_container_width=True)

st.download_button(
    "Download CSV",
    filtered_df.to_csv(index=False),
    "tiktok_leads.csv",
    "text/csv"
)
