# TikTok Lead Scraper

## Overview
This project is an automated TikTok lead generation system that:
- Scrapes influencers using hashtags, keywords, and profiles
- Filters and cleans data
- Exports results to Google Sheets automatically
- Displays data in a live web dashboard (Streamlit)

## Features
- Multi-source scraping (hashtags + keywords + profiles)
- Deduplication system
- Follower-based filtering
- Google Sheets auto export
- Streamlit dashboard (live data view)
- CSV download from dashboard

## Tech Stack
- Python
- Apify API
- Google Sheets API
- gspread
- Streamlit

## Workflow
TikTok → Apify → Python Processing → Google Sheets → Streamlit Dashboar

## Setup
1. Add Apify API key in `config.py`
2. Add Google service account JSON as `credentials.json`
3. Share Google Sheet with service account email
4. Install dependencies:
    pip install -r requirements.txt

## Run
    python main.py    

## Dashboard
    python -m streamlit run dashboard.py

## Notes
- credentials.json is excluded for security
- Only public TikTok data is used

## Use Cases
- Influencer marketing
- Lead generation
- Market research

## Screenshots

### 1. Dashboard View
![Dashboard](screenshots/dashboard.png)

### 2. Filter Example
![Filters](screenshots/filtered_dashboard.png)

### 3. Google Sheets Output
![Sheets](screenshots/gsheet_output.png)