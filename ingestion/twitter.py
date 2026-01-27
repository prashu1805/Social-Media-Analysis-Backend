from database.db import SessionLocal
from database import crud
import random

def fetch_twitter_posts():
    """
    NOTE:
    Twitter API is paid.
    This function simulates real-time ingestion.
    """

    mock_tweets = [
        "AI is changing the future 🚀",
        "FastAPI vs Flask debate continues",
        "Data Analytics dashboards are trending",
        "Python is dominating backend development"
    ]

    db = SessionLocal()

    for tweet in mock_tweets:
        crud.create_post(
            db,
            platform="twitter",
            content=tweet,
            likes=random.randint(10, 500),
            comments=random.randint(1, 100)
        )

    db.close()
    return {"status": "twitter mock data ingested"}
