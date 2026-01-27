from sqlalchemy import Column,Integer,String,DateTime
from datetime import datetime
from database.db import Base

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String, index=True)       # e.g., Twitter, YouTube
    content = Column(String)                    # The text/content of the post/video
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    sentiment = Column(String, default="neutral")  # positive / negative / neutral
    engagement = Column(Integer, default=0)        # likes + comments + shares
    created_at = Column(DateTime, default=datetime.utcnow)
