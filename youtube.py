import httpx
YOUTUBE_BASE_URL = "https://www.googleapis.com/youtube/v3"


def _safe_int(value, default=0):
    try:
        return int(value)
    except Exception:
        return default


async def _yt_get(url: str, params: dict):
    """
    Safe GET wrapper:
    - Does NOT crash the server
    - Returns (json_data, None) on success
    - Returns (None, error_dict) on failure
    """
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.get(url, params=params)

        # If API error, return details instead of raising exception
        if r.status_code != 200:
            return None, {
                "error": "YouTube API request failed",
                "status_code": r.status_code,
                "response": r.text[:2000],  # limit large output
            }

        return r.json(), None


# ---------------- CHANNEL KPIs ----------------
async def fetch_channel_kpis(api_key: str, channel_id: str):
    url = f"{YOUTUBE_BASE_URL}/channels"
    params = {
        "part": "snippet,statistics",
        "id": channel_id,
        "key": api_key,
    }

    data, err = await _yt_get(url, params)
    if err:
        return {"error": "YouTube API failed (channels.list)", "details": err}

    items = data.get("items", [])
    if not items:
        return {"error": "Channel not found. Check Channel ID (UC...).", "channelId": channel_id}

    ch = items[0]
    snippet = ch.get("snippet", {})
    stats = ch.get("statistics", {})

    return {
        "channelId": channel_id,
        "title": snippet.get("title"),
        "description": snippet.get("description"),
        "publishedAt": snippet.get("publishedAt"),
        "kpis": {
            "subscribers": _safe_int(stats.get("subscriberCount")),
            "totalViews": _safe_int(stats.get("viewCount")),
            "totalVideos": _safe_int(stats.get("videoCount")),
        },
    }


# ---------------- LATEST VIDEO IDS ----------------
async def fetch_latest_video_ids(api_key: str, channel_id: str, limit: int = 12):
    url = f"{YOUTUBE_BASE_URL}/search"
    params = {
        "part": "id",
        "channelId": channel_id,
        "order": "date",
        "type": "video",
        "maxResults": min(max(limit, 1), 50),
        "key": api_key,
    }

    data, err = await _yt_get(url, params)
    if err:
        return [], {"error": "YouTube API failed (search.list)", "details": err}

    video_ids = []
    for item in data.get("items", []):
        vid = (item.get("id") or {}).get("videoId")
        if vid:
            video_ids.append(vid)

    return video_ids, None


# ---------------- VIDEO STATS ----------------
async def fetch_videos_stats(api_key: str, video_ids: list):
    if not video_ids:
        return [], None

    url = f"{YOUTUBE_BASE_URL}/videos"
    params = {
        "part": "snippet,statistics",
        "id": ",".join(video_ids),
        "key": api_key,
    }

    data, err = await _yt_get(url, params)
    if err:
        return [], {"error": "YouTube API failed (videos.list)", "details": err}

    results = []

    for video in data.get("items", []):
        snippet = video.get("snippet", {})
        stats = video.get("statistics", {})

        views = _safe_int(stats.get("viewCount"))
        likes = _safe_int(stats.get("likeCount"))
        comments = _safe_int(stats.get("commentCount"))

        engagement = 0.0
        if views > 0:
            engagement = ((likes + comments) / views) * 100.0

        results.append(
            {
                "videoId": video.get("id"),
                "title": snippet.get("title"),
                "publishedAt": snippet.get("publishedAt"),
                "thumbnail": (snippet.get("thumbnails", {}).get("medium") or {}).get("url"),
                "views": views,
                "likes": likes,
                "comments": comments,
                "engagementRate": round(engagement, 2),
            }
        )

    # Keep original order (same as search results)
    order = {vid: i for i, vid in enumerate(video_ids)}
    results.sort(key=lambda x: order.get(x["videoId"], 999999))

    return results, None
