"""Verify FreeLLMAPI model discovery without sending any inference requests.
Run only in the trusted private network. Secrets are read from the environment.
"""
import json
import os
import urllib.request
from urllib.parse import urlsplit

base = os.environ.get("FREELLMAPI_BASE_URL", "").rstrip("/")
key = os.environ.get("FREELLMAPI_UNIFIED_KEY", "")
if not base or not key:
    raise SystemExit("FREELLMAPI_BASE_URL and FREELLMAPI_UNIFIED_KEY are required.")
url = urlsplit(base)
if url.username or url.password or url.query or url.fragment:
    raise SystemExit("Use a base URL without embedded credentials.")
if url.scheme != "https" and not (url.scheme == "http" and (url.hostname in ("localhost", "127.0.0.1") or (url.hostname or "").endswith(".railway.internal"))):
    raise SystemExit("Use HTTPS or a trusted private Railway/local address.")
if not base.endswith("/v1"):
    base += "/v1"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None
req = urllib.request.Request(base + "/models", headers={"Authorization": "Bearer " + key, "Accept": "application/json"})
try:
    with urllib.request.build_opener(NoRedirect).open(req, timeout=15) as response:
        payload = json.load(response)
except Exception as exc:
    raise SystemExit("Model discovery failed: " + type(exc).__name__)
models = payload.get("data")
if not isinstance(models, list):
    raise SystemExit("Unexpected model catalog format.")
print("Authenticated model discovery succeeded. Model count:", len(models))
print("Explicitly free-tagged model IDs (not proof of zero cost):")
for entry in models:
    model = entry.get("id", "")
    if isinstance(model, str) and model.endswith(":free"):
        print(json.dumps(model))
print("No inference calls were made. Verify provider billing and fallback rules separately.")
