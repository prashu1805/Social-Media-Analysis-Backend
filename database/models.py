from sqlalchemy import Column, Integer, String, DateTime
from database.db import Base
from datetime import datetime

class SocialPost(Base):
    __tablename__ = "social_posts"

    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String)
    content = Column(String)
    likes = Column(Integer)
    comments = Column(Integer)
    sentiment = Column(String)
    engagement = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

