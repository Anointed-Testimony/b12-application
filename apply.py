import json
import hmac
import hashlib
import requests
from datetime import datetime

url = "https://b12.io/apply/submission"

payload = {
    "action_run_link": "https://github.com/YOUR_USERNAME/YOUR_REPO/actions/runs/RUN_ID",
    "email": "you@example.com",
    "name": "Your Name",
    "repository_link": "https://github.com/YOUR_USERNAME/YOUR_REPO",
    "resume_link": "https://your-resume-link.com",
    "timestamp": datetime.utcnow().isoformat() + "Z"
}

body = json.dumps(payload, separators=(",", ":"), sort_keys=True)

secret = "hello-there-from-b12"

signature = hmac.new(
    secret.encode(),
    body.encode(),
    hashlib.sha256
).hexdigest()

headers = {
    "Content-Type": "application/json",
    "X-Signature-256": f"sha256={signature}"
}

response = requests.post(url, data=body, headers=headers)

print(response.text)
