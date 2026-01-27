import requests
from database.db import SessionLocal
from database import crud

YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"

def fetch_youtube_videos(query="technology", max_results=5):
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": max_results,
        "key": "YOUR_API_KEY"
    }

    response = requests.get(YOUTUBE_SEARCH_URL, params=params)
    data = response.json()

    db = SessionLocal()

    for item in data.get("items", []):
        title = item["snippet"]["title"]
        description = item["snippet"]["description"]

        crud.create_post(
            db,
            platform="youtube",
            content=f"{title} - {description}",
            likes=0,
            comments=0
        )

    db.close()
    return {"status": "youtube data ingested"}
