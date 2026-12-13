# einzztools (Python)

Stdlib-only client for the **paid** API at `https://einzzcookie.org/v1/`.

```python
import einzztools
einzztools.EMAIL = "you@example.com"
einzztools.API_KEY = "einzztools-..."

status, data = einzztools.user_info("tiktok")
status, data = einzztools.video_info("https://vm.tiktok.com/ZNxxxx/")
status, data = einzztools.me()
```

See the repository root `README.md` for the full endpoint list.  
Legacy paths like `user/userInfo` or `video/videoComments` are **not** valid on `/v1` anymore.
