
from apify_client import ApifyClient

client = ApifyClient('YOUR_APIFY_TOKEN')

run_input = {
    "resultsPerPage": 10,
    "region": "AE", 
    "shouldDownloadVideo": False,
    "shouldDownloadCovers": False
}

print("Fetching the latest trends...**********************")
run = client.actor("clockworks/tiktok-trending-scraper").call(run_input=run_input)

trends_data = []
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    video_info = {
        "id": item.get("id"),
        "url": item.get("webVideoUrl"),
        "description": item.get("text"),
        "music": item.get("musicMeta", {}).get("musicName"), 
        "stats": item.get("stats"), 
        "author": item.get("authorMeta", {}).get("name")
    }
    trends_data.append(video_info)

print(f"Successfully fetched {len(trends_data)} trending videos.***********")