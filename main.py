from fastapi import FastAPI
from database.db import engine
from models.post import Base
from routers.analytics import router as analytics_router

import threading
from ingestion.live_generator import generate_live_posts

app = FastAPI(title="Social Media Analytics API")

# Create DB tables
Base.metadata.create_all(bind=engine)

# Start live generator
threading.Thread(target=generate_live_posts, daemon=True).start()

# Routers
app.include_router(analytics_router)

@app.get("/")
def root():
    return {"status": "API running 🚀"}
