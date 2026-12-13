"""GET /v1/user?username= — profile info"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))
import einzztools

einzztools.EMAIL = "you@example.com"
einzztools.API_KEY = "einzztools-xxxxxxxxxxxxxxxxxxxxx"

status, data = einzztools.user_info("tiktok")
print(status)
print(json.dumps(data, indent=2)[:1500])
