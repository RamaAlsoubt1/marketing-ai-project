
import os
from openai import OpenAI 

class StrategyAnalyzer:
    def __init__(self):
        self.token = os.getenv("GITHUB_TOKEN")
        self.endpoint = "https://models.github.ai/inference"
        self.model_name = "openai/gpt-4o"

        self.client = OpenAI(
            base_url=self.endpoint, 
            api_key=self.token,
        )
        
        print("[*] StrategyAnalyzer Ready (Using direct configuration)")

    def analyze_trend(self, video_data, brand_profile):
        tag = video_data.get("name") or video_data.get("hashtagName") or "Unknown"
        views = video_data.get("viewCount") or video_data.get("views") or "0"

        prompt = f"""
        Analyze if this TikTok trend fits our brand:
        - Trend: #{tag} ({views} views)
        - Brand Profile: {brand_profile}

        Output (English):
        1. PSYCHOLOGICAL DRIVERS
        2. BRAND ALIGNMENT SCORE (Yes/No)
        3. CREATIVE CONCEPT (Quiet Luxury approach)
        """

        try:
            print(f"[*] Sending Strategic Prompt for #{tag}...")
            response = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are a Senior Luxury Marketing Strategist."},
                    {"role": "user", "content": prompt}
                ],
                model=self.model_name,
                temperature=1.0,
                top_p=1.0,
                max_tokens=1000,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"API ERROR: {str(e)}"