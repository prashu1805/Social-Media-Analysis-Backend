import random
import time
from database.db import SessionLocal
from models.post import Post

PLATFORMS = ["twitter", "youtube"]
CONTENTS = [
    "AI is changing everything!",
    "New product launch 🚀",
    "Data analytics is powerful",
    "Python vs JavaScript debate",
    "FastAPI is amazing!"
]

def generate_live_posts():
    db = SessionLocal()
    while True:
        post = Post(
            platform=random.choice(PLATFORMS),
            content=random.choice(CONTENTS),
            likes=random.randint(0, 500),
            comments=random.randint(0, 200),
            shares=random.randint(0, 100),
            sentiment=random.choice(["positive", "neutral", "negative"])
        )
        db.add(post)
        db.commit()
        time.sleep(10)  # every 10 seconds
