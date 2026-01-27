from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.db import engine
from models.post import Base
from routers.analytics import router as analytics_router

import threading
from ingestion.live_generator import generate_live_posts

# -----------------------------
# Create FastAPI app
# -----------------------------
app = FastAPI(title="Social Media Analytics API")

# -----------------------------
# Enable CORS (REQUIRED for Netlify)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://social-media-analysis.netlify.app/"],  # later replace with Netlify URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Create database tables
# -----------------------------
Base.metadata.create_all(bind=engine)

# -----------------------------
# Include analytics router
# Final endpoints:
# /analytics/posts
# /analytics/summary
# -----------------------------
app.include_router(analytics_router, prefix="/analytics", tags=["Analytics"])

# -----------------------------
# Start live data generator
# -----------------------------
@app.on_event("startup")
def start_live_data():
    thread = threading.Thread(
        target=generate_live_posts,
        daemon=True
    )
    thread.start()

# -----------------------------
# Root health check
# -----------------------------
@app.get("/")
def root():
    return {"status": "Backend running successfully 🚀"}
