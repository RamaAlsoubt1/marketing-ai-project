import os
import time
import sys
import io
from datetime import datetime
from dotenv import load_dotenv
from scrapers.tiktok_logic import TikTokScraper
from processors.strategy_analyzer import StrategyAnalyzer

# ملاحظة: يمكنكِ تفعيل الأسطر أدناه إذا واجهتِ مشاكل في ظهور النصوص العربية في تيرمينال ويندوز
# os.environ["PYTHONIOENCODING"] = "utf-8"
# if sys.platform == "win32":
#     sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def main():
    load_dotenv()
    
    # إعداد اسم الملف بناءً على التسمية المتفق عليها (Trend Insight Report)
    date_str = datetime.now().strftime("%Y-%m-%d_%H-%M")
    report_filename = f"Trend_Insight_Report_{date_str}.md"

    print("\n" + "="*60)
    print("   AUTONOMOUS MARKETING STRATEGY SYSTEM - PHASE 1")
    print("="*60)

    try:
        apify_token = os.getenv('APIFY_TOKEN')
        github_token = os.getenv('GITHUB_TOKEN')

        if not apify_token or not github_token:
            raise ValueError("Missing API Tokens! Check your .env file.")

        # تهيئة الكلاسات كما هي في كودكِ المستقر
        scraper = TikTokScraper(apify_token)
        analyzer = StrategyAnalyzer() 
        
        print(f"✅ Systems Initialized. Insights will be saved to: {report_filename}")

        luxury_car_profile = (
            "High-end luxury automotive brand. Core values: Absolute silence, "
            "minimalist elegance, cutting-edge 'invisible' technology, and prestige."
        )

        print("\n[*] Step 1: Fetch trends from TikTok...")
        trends = scraper.get_trending_videos(region='AE', limit=3)

        if not trends:
            print("[!] No trends found.")
            return

        # فتح الملف لحفظ تقارير التحليل (Insights)
        with open(report_filename, "w", encoding="utf-8") as f:
            f.write(f"# 🔍 Trend Insight & Analysis Report\n")
            f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
            f.write(f"**Target Profile:** Luxury Automotive Brand\n\n")
            f.write("---\n\n")

            for i, video in enumerate(trends, 1):
                hashtag = video.get("name") or video.get("hashtagName") or "Unknown"
                print(f"\n>>> Analyzing Trend #{i}: #{hashtag}")
                
                # استدعاء المحلل
                report = analyzer.analyze_trend(video, luxury_car_profile)
                
                # طباعة النتيجة في التيرمينال كما في كودك الأصلي
                print("\n" + "-"*30)
                print("--- STRATEGIC TREND REPORT ---")
                print("-"*30)
                print(report)
                print("="*60)

                # حفظ التحليل في الملف بصيغة Markdown منظمة
                f.write(f"## 📊 Analysis #{i}: #{hashtag}\n")
                f.write(f"{report}\n")
                f.write("\n---\n\n")
                
                print(f"✅ Insight for #{hashtag} saved to file.")

                if i < len(trends):
                    print("[!] Cooling down for 10 seconds...")
                    time.sleep(10)

        print(f"\n✨ Done! All insights have been archived in: {report_filename}")

    except Exception as e:
        print(f"[!] Critical Error: {e}")

if __name__ == "__main__":
    main()