from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from youtube import (
    fetch_channel_kpis,
    fetch_latest_video_ids,
    fetch_videos_stats,
)

# --------------------------------------------------
# CREATE FASTAPI APP
# --------------------------------------------------
app = FastAPI(title="Social Media Analytics Backend")

# --------------------------------------------------
# GLOBAL ERROR HANDLER (shows real error instead of just 500)
# --------------------------------------------------
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": "Internal Server Error", "details": str(exc)},
    )

# --------------------------------------------------
# CORS (allow React)
# --------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://192.168.1.5:3000",  # optional - remove if not needed
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# CONFIG
# --------------------------------------------------
# ✅ Paste your REAL YouTube API key here
YOUTUBE_API_KEY = "AIzaSyBLiAw-f-f0xQYnkb8PLZMVoJys-nToULo"

# ✅ Default Channel (you can change this anytime)
DEFAULT_CHANNEL_ID = "UCX6OQ3DkcsbYNE6H8uQQuVA"  # Mrbeast(good for testing)


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------
@app.get("/health")
def health():
    return {"status": "ok"}


# --------------------------------------------------
# YOUTUBE DASHBOARD ENDPOINT
# --------------------------------------------------
@app.get("/analytics/youtube/channel")
async def youtube_channel_dashboard(
    channelId: str = Query(None, description="YouTube Channel ID (UC...)"),
    limit: int = Query(12, ge=1, le=50),
):
    if not channelId:
        channelId = DEFAULT_CHANNEL_ID

    # Channel KPIs
    channel = await fetch_channel_kpis(YOUTUBE_API_KEY, channelId)
    if channel.get("error"):
        return channel

    # Latest video IDs
    video_ids, err = await fetch_latest_video_ids(YOUTUBE_API_KEY, channelId, limit)
    if err:
        return err

    # Video stats
    videos, err2 = await fetch_videos_stats(YOUTUBE_API_KEY, video_ids)
    if err2:
        return err2

    total_views_latest = sum(v.get("views", 0) for v in videos)
    avg_engagement = (
        round(sum(v.get("engagementRate", 0) for v in videos) / len(videos), 2)
        if videos
        else 0.0
    )

    return {
        "channel": channel,
        "latest": {
            "limit": limit,
            "totalViewsLatestVideos": total_views_latest,
            "avgEngagementRateLatestVideos": avg_engagement,
            "videos": videos,
        },
    }


# --------------------------------------------------
# POSTS ENDPOINT (frontend-compatible)
# --------------------------------------------------
@app.get("/analytics/posts")
async def analytics_posts(
    channelId: str = Query(None),
    limit: int = Query(12, ge=1, le=50),
):
    if not channelId:
        channelId = DEFAULT_CHANNEL_ID

    video_ids, err = await fetch_latest_video_ids(YOUTUBE_API_KEY, channelId, limit)
    if err:
        return err

    videos, err2 = await fetch_videos_stats(YOUTUBE_API_KEY, video_ids)
    if err2:
        return err2

    posts = []
    for v in videos:
        posts.append(
            {
                "platform": "youtube",
                "postId": v.get("videoId"),
                "title": v.get("title"),
                "publishedAt": v.get("publishedAt"),
                "thumbnail": v.get("thumbnail"),
                "metrics": {
                    "views": v.get("views", 0),
                    "likes": v.get("likes", 0),
                    "comments": v.get("comments", 0),
                    "engagementRate": v.get("engagementRate", 0.0),
                },
            }
        )

    return {"posts": posts, "count": len(posts), "channelId": channelId}
