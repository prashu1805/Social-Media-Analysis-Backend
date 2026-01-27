from ingestion.youtube import fetch_youtube_videos
from ingestion.twitter import fetch_twitter_posts
import time

def start_scheduler():
    while True:
        print("Fetching YouTube data...")
        fetch_youtube_videos()

        print("Fetching Twitter data...")
        fetch_twitter_posts()

        time.sleep(60)  # every 1 minute
