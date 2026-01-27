from sqlalchemy.orm import Session
from database.models import SocialPost
from processing.sentiment import analyze_sentiment
from processing.metrics import calculate_engagement

def create_post(db: Session, platform: str, content: str, likes: int, comments: int):
    sentiment = analyze_sentiment(content)
    engagement = calculate_engagement(likes, comments)

    post = SocialPost(
        platform=platform,
        content=content,
        likes=likes,
        comments=comments,
        sentiment=sentiment,
        engagement=engagement
    )

    db.add(post)
    db.commit()
    db.refresh(post)
    return post

def get_all_posts(db: Session):
    return db.query(SocialPost).all()

