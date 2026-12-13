# EinzzTools

**Site:** [https://einzzcookie.org/](https://einzzcookie.org/)  
**API docs / account:** [https://einzzcookie.org/api](https://einzzcookie.org/api) · [https://einzzcookie.org/docs](https://einzzcookie.org/docs) · [https://einzzcookie.org/account](https://einzzcookie.org/account)  
**Status:** [https://einzzcookie.org/status](https://einzzcookie.org/status) · [Credits](https://einzzcookie.org/credits)

TikTok OSINT \& media tools — free web multi-tool plus a **paid API**.  
Built by [EinzzCookie](https://einzzcookie.org/credits).

!\[fmhy](https://cdn.jsdelivr.net/gh/JMcrafter26/badges@main/src/assets/available/fmhy/cozy.svg)

\---

## Two surfaces

|Surface|Base|Auth|Purpose|
|-|-|-|-|
|**Free web tools**|`https://einzzcookie.org/` · `/api/tools/\*`|Turnstile / browser|Multi lookup UI (users, videos, likes, reposts, …)|
|**Paid API**|`https://einzzcookie.org/v1/`|`X-Email` + `X-Api-Key`|Programmatic access, daily quota|

This repository documents the **paid API** and ships a small Python client + examples.

\---

## Paid API

**Base URL:** `https://einzzcookie.org/v1/`

### Authentication

Every request needs **both** headers. They must belong to the same account and an active key/plan.  
Send them as headers only — never in the query string.

```http
X-Email: you@example.com
X-Api-Key: einzztools-xxxxxxxxxxxxxxxxxxxxx
```

Get a key after Google sign-in at [https://einzzcookie.org/account](https://einzzcookie.org/account).

### Optional headers

|Header|When|
|-|-|
|`X-Session-Id`|Your TikTok `sessionid` for private / restricted content (own account). Prefer header over query.|
|`X-Save-History`|`true` / `false` if request history is enabled for your plan|

### Rate limit

Daily quota resets at **00:00 UTC**. Response headers:

```http
X-RateLimit-Limit: 2500
X-RateLimit-Remaining: 2438
X-RateLimit-Reset: 30140
```

In Python, after any call:

```python
import einzztools
print(einzztools.last\_rate\_limit)
# {"limit": 2500, "remaining": 2438, "reset\_seconds": 30140}
```

Going far over the daily limit can **block** the key until support unblocks it.

### Endpoints (current)

All paths are relative to `/v1/`. Unless noted, method is **GET**.

|Path|Parameters|Notes|
|-|-|-|
|`user` or `user/info`|`username`|Profile info|
|`video` or `video/info`|`url`|Video **or** photo-post info|
|`likes`|`username`, `cursor`, `pages`|Liked videos|
|`reposts`|`username`, `cursor`, `count`|Reposts|
|`story`|`username`|Stories (session may help)|
|`comments`|`url` or `videoId`, `cursor`|Comment list|
|`live`|`username`|Live status / stream meta|
|`download`|`url`|Direct media URLs|
|`monitor`|`username`, `timeout`, `webhook`|Short activity poll|
|`me`|—|Plan, limit, used, remaining|

> \*\*Path change (SaaS v2):\*\* older docs used nested paths such as `user/userInfo`, `video/videoComments`, `other/userQrcode`. Those \*\*no longer exist\*\* on `/v1`. Use the table above.

### Quick start (Python)

```bash
# from this repo
export EINZZTOOLS\_EMAIL="you@example.com"
export EINZZTOOLS\_API\_KEY="einzztools-xxxxxxxx"
python examples/other/me.py
```

```python
import sys
sys.path.insert(0, "python")
import einzztools
import json

einzztools.EMAIL = "you@example.com"
einzztools.API\_KEY = "einzztools-xxxxxxxxxxxxxxxxxxxxx"

status, data = einzztools.video\_info("https://vm.tiktok.com/ZNxxxxxxxx/")
print(status)
print(json.dumps(data, indent=2)\[:1000])

status, data = einzztools.user\_info("tiktok")
print(data.get("success"), (data.get("data") or {}).get("username"))

status, me = einzztools.me()
print(me)
```

Or the generic caller:

```python
status, data = einzztools.call("likes", username="tiktok", pages=2)
status, data = einzztools.call(
    "video",
    url="https://www.tiktok.com/@tiktok/video/7234567890123456789",
    session\_id="optional\_tiktok\_sessionid",  # → X-Session-Id header
)
```

### curl

```bash
curl 'https://einzzcookie.org/v1/user?username=tiktok' \\
  -H 'X-Email: you@example.com' \\
  -H 'X-Api-Key: einzztools-xxxxxxxxxxxxxxxxxxxxx'

curl 'https://einzzcookie.org/v1/video?url=https://vm.tiktok.com/ZNxxxxxxxx/' \\
  -H 'X-Email: you@example.com' \\
  -H 'X-Api-Key: einzztools-xxxxxxxxxxxxxxxxxxxxx'

curl 'https://einzzcookie.org/v1/me' \\
  -H 'X-Email: you@example.com' \\
  -H 'X-Api-Key: einzztools-xxxxxxxxxxxxxxxxxxxxx'
```

### Session ID (private content)

For **your own** private account, videos, or stories, send the TikTok cookie `sessionid` as:

```http
X-Session-Id: <sessionid value>
```

Supported on the same tools that accept session on the free site (profile, likes, story, reposts, video info, comments, download). **Never** put the session id in the URL if you can avoid it.

\---

## Repository layout

```text
├── README.md                 ← this file
├── LICENSE
├── timeline.md               ← product history
├── status.log                ← optional status notes
├── python/
│   └── einzztools.py         ← paid API client (stdlib only)
└── examples/
    ├── user/                 ← user\_info, likes, reposts, story, live, monitor
    ├── video/                ← video\_info, comments, download
    └── other/                ← me (quota)
```

\---

## Response shape

Successful paid calls return JSON roughly like:

```json
{
  "success": true,
  "data": { }
}
```

Errors:

```json
{
  "success": false,
  "message": "Daily limit reached. Resets at 00:00 UTC."
}
```

HTTP status: `200` ok · `400` bad input · `401` auth · `403` blocked/forbidden · `404` unknown route or missing entity · `429` rate limit · `502` upstream.

\---

## Support \& donations

* Site status: [https://einzzcookie.org/status](https://einzzcookie.org/status)
* Telegram: **@EinzzCookie**
* Donations: [https://einzzcookie.org/donate](https://einzzcookie.org/donate) · [Ko-fi](https://ko-fi.com/einzzcookie) · [Buy Me a Coffee](https://buymeacoffee.com/einzzcookie)

Unofficial tools. Not affiliated with TikTok / ByteDance. Use responsibly and within TikTok’s terms and applicable law.

