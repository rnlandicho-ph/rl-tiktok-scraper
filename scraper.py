from apify_client import ApifyClient
from config import APIFY_TOKEN, HASHTAGS, KEYWORDS, PROFILES

client = ApifyClient(APIFY_TOKEN)
actor_id = "clockworks/tiktok-scraper"


def run_scraper(input_data):
    run = client.actor(actor_id).call(run_input=input_data)
    return client.dataset(run["defaultDatasetId"]).list_items().items


def get_hashtag_data():
    return run_scraper({
        "hashtags": HASHTAGS,
        "maxProfilesPerQuery": 20
    })


def get_keyword_data():
    return run_scraper({
        "searchQueries": KEYWORDS,
        "maxProfilesPerQuery": 20
    })


def get_profile_data():
    return run_scraper({
        "profiles": PROFILES
    })


def collect_all_data():
    return get_hashtag_data() + get_keyword_data() + get_profile_data()