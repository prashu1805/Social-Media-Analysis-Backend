from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import SessionLocal
from models.post import Post

router = APIRouter()

# -------------------------
# DB Dependency
# -------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------------
# GET ALL POSTS
# URL: /analytics/posts
# -------------------------
@router.get("/posts")
def get_posts(db: Session = Depends(get_db)):
    posts = db.query(Post).all()
    return posts

# -------------------------
# GET SUMMARY
# URL: /analytics/summary
# -------------------------
@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    posts = db.query(Post).all()

    total_posts = len(posts)
    total_likes = sum(p.likes for p in posts)
    total_comments = sum(p.comments for p in posts)
    total_shares = sum(p.shares for p in posts)

    avg_engagement = 0
    if total_posts > 0:
        avg_engagement = round(
            (total_likes + total_comments + total_shares) / total_posts, 2
        )

    return {
        "total_posts": total_posts,
        "total_likes": total_likes,
        "total_comments": total_comments,
        "total_shares": total_shares,
        "avg_engagement": avg_engagement
    }
