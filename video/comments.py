"""GET /v1/comments?url= or ?videoId=&cursor="""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))
import einzztools

einzztools.EMAIL = "you@example.com"
einzztools.API_KEY = "einzztools-xxxxxxxxxxxxxxxxxxxxx"

status, data = einzztools.comments(url="https://www.tiktok.com/@tiktok/video/7234567890123456789")
print(status)
print(json.dumps(data, indent=2)[:1500])
