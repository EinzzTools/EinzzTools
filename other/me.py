"""GET /v1/me — quota / plan status for your key"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))
import einzztools

einzztools.EMAIL = "you@example.com"
einzztools.API_KEY = "einzztools-xxxxxxxxxxxxxxxxxxxxx"

status, data = einzztools.me()
print(status)
print(json.dumps(data, indent=2))
print("rate limit headers:", einzztools.last_rate_limit)
