from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import threading

from database.db import engine
from models.post import Base
from routers.analytics import router as analytics_router
from ingestion.live_generator import generate_live_posts

# -----------------------------
# Create FastAPI app
# -----------------------------
app = FastAPI(title="Social Media Analytics Dashboard")

# -----------------------------
# Enable CORS (Frontend Access)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://social-media-analysis.netlify.app/"],  # allow React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Create Database Tables
# -----------------------------
Base.metadata.create_all(bind=engine)

# -----------------------------
# Include Routers
# -----------------------------
app.include_router(analytics_router, prefix="/analytics", tags=["Analytics"])

# -----------------------------
# Start Live Data Generator
# -----------------------------
@app.on_event("startup")
def start_live_data():
    thread = threading.Thread(
        target=generate_live_posts,
        daemon=True
    )
    thread.start()

# -----------------------------
# Root Health Check
# -----------------------------
@app.get("/")
def root():
    return {"status": "Backend is running 🚀"}
