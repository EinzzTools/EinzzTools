"""GET /v1/story?username= — stories (session may be required for some accounts)"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))
import einzztools

einzztools.EMAIL = "you@example.com"
einzztools.API_KEY = "einzztools-xxxxxxxxxxxxxxxxxxxxx"

status, data = einzztools.story("tiktok")
# private stories:
# status, data = einzztools.story("your_username", session_id="YOUR_TIKTOK_SESSIONID")
print(status)
print(json.dumps(data, indent=2)[:1500])
