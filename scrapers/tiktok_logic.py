from apify_client import ApifyClient
import os

class TikTokScraper:
    def __init__(self, token):
        if not token:
            raise ValueError("APIFY_TOKEN is missing from .env file!")
        self.client = ApifyClient(token)

    def get_trending_videos(self, region='SA', limit=5):
        """Currently trending videos pull using Stable Explorer"""
        run_input = {
            "type": "trends",
            "resultsPerPage": limit,
            "region": region,
            "shouldDownloadVideo": False,
            "shouldDownloadCovers": False
        }
        
        try:
           
            run = run = self.client.actor("clockworks/tiktok-trends-scraper").call(run_input=run_input)
            return list(self.client.dataset(run["defaultDatasetId"]).iterate_items())
        except Exception as e:
            print(f"[!] An error occurred while connecting to Apify: {e}")
            return []


