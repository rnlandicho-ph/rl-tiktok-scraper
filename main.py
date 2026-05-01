from scraper import collect_all_data
from sheets_export import export_to_sheet
from config import MIN_FOLLOWERS


def clean_data(items):
    leads = []
    seen = set()

    for item in items:
        author = item.get("authorMeta", {})
        username = author.get("name")
        followers = author.get("fans", 0)

        if not username:
            continue

        if followers < MIN_FOLLOWERS:
            continue

        if username in seen:
            continue

        seen.add(username)

        leads.append({
            "username": username,
            "followers": followers,
            "bio": author.get("signature", ""),
            "profile_url": f"https://www.tiktok.com/@{username}",
            "source": item.get("searchQuery", "mixed")
        })

    return leads


def main():
    print("Running TikTok scraper...")

    raw_data = collect_all_data()
    leads = clean_data(raw_data)

    print(f"Collected {len(leads)} leads.")

    export_to_sheet(leads)

    print("Exported to Google Sheets successfully.")


if __name__ == "__main__":
    main()