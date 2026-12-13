"""
EinzzTools paid API client (Python 3, stdlib only).

Base: https://einzzcookie.org/v1/
Auth headers (required on every call):
  X-Email:    the Google email you use on /account
  X-Api-Key:  einzztools-...

Optional:
  X-Session-Id:   your TikTok sessionid (private content)
  X-Save-History: true|false  (if the server supports request history)

Configure once:
  import einzztools
  einzztools.EMAIL = "you@example.com"
  einzztools.API_KEY = "einzztools-xxxxxxxx"
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Optional, Tuple

BASE = os.environ.get("EINZZTOOLS_BASE", "https://einzzcookie.org/v1/").rstrip("/") + "/"
EMAIL = os.environ.get("EINZZTOOLS_EMAIL", "")
API_KEY = os.environ.get("EINZZTOOLS_API_KEY", "")

last_rate_limit: dict = {}


def _read_limits(headers) -> dict:
    def num(name: str):
        v = headers.get(name)
        return int(v) if v is not None and str(v).isdigit() else None

    return {
        "limit": num("X-RateLimit-Limit"),
        "remaining": num("X-RateLimit-Remaining"),
        "reset_seconds": num("X-RateLimit-Reset"),
    }


def _send(req: urllib.request.Request) -> Tuple[int, Any]:
    global last_rate_limit
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            last_rate_limit = _read_limits(r.headers)
            body = r.read().decode()
            return r.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        last_rate_limit = _read_limits(e.headers)
        raw = e.read().decode() if e.fp else ""
        try:
            data = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            data = {"success": False, "message": raw or e.reason}
        return e.code, data


def call(
    path: str,
    *,
    session_id: Optional[str] = None,
    save_history: Optional[bool] = None,
    method: str = "GET",
    **params,
) -> Tuple[int, Any]:
    """
    Call a paid API route under /v1/.

    path examples:
      "user" | "user/info"
      "video" | "video/info"
      "likes", "reposts", "story", "comments", "live", "download", "monitor", "me"

    session_id: TikTok sessionid → X-Session-Id (never put it in the query string).
    save_history: if False, sends X-Save-History: false when supported by the server.
    """
    if not EMAIL or not API_KEY:
        raise RuntimeError(
            "Set einzztools.EMAIL and einzztools.API_KEY "
            "(or env EINZZTOOLS_EMAIL / EINZZTOOLS_API_KEY)"
        )

    path = path.lstrip("/")
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    url = BASE + path + (("?" + query) if query else "")

    headers = {
        "X-Email": EMAIL,
        "X-Api-Key": API_KEY,
        "Accept": "application/json",
        "User-Agent": "einzztools-python/2.0",
    }
    if session_id:
        headers["X-Session-Id"] = session_id
    if save_history is False:
        headers["X-Save-History"] = "false"
    elif save_history is True:
        headers["X-Save-History"] = "true"

    req = urllib.request.Request(url, headers=headers, method=method.upper())
    return _send(req)


# ---- convenience wrappers (correct /v1 paths) ----

def user_info(username: str, **kw):
    return call("user", username=username, **kw)


def video_info(url: str, **kw):
    return call("video", url=url, **kw)


def likes(username: str, cursor: int = 0, pages: int = 3, **kw):
    return call("likes", username=username, cursor=cursor, pages=pages, **kw)


def reposts(username: str, cursor: str = "0", count: int = 30, **kw):
    return call("reposts", username=username, cursor=cursor, count=count, **kw)


def story(username: str, **kw):
    return call("story", username=username, **kw)


def comments(url: str = None, video_id: str = None, cursor: int = 0, **kw):
    params = {"cursor": cursor, **kw}
    if url:
        params["url"] = url
    if video_id:
        params["videoId"] = video_id
    return call("comments", **params)


def live(username: str, **kw):
    return call("live", username=username, **kw)


def download(url: str, **kw):
    return call("download", url=url, **kw)


def monitor(username: str, timeout: int = 10000, webhook: str = None, **kw):
    return call("monitor", username=username, timeout=timeout, webhook=webhook, **kw)


def me(**kw):
    return call("me", **kw)
