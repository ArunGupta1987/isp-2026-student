import json
import urllib.request
import uuid
from pathlib import Path


def load_env(path):
    env = {}
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


env = load_env(Path(__file__).with_name(".env"))

event = {
    "api_key": env["POSTHOG_KEY"],
    "event": "$ai_generation",
    "distinct_id": "asha-loan-desk",
    "properties": {
        "$ai_trace_id": str(uuid.uuid4()),
        "$ai_span_name": "extract-numbers",
        "$ai_model": "claude-haiku-5-5",
        "$ai_provider": "anthropic",
        "$ai_input_tokens": 1000,
        "$ai_output_tokens": 200,
    },
}

req = urllib.request.Request(
    env["POSTHOG_HOST"].rstrip("/") + "/i/v0/e/",
    data=json.dumps(event).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req) as resp:
    print(resp.status, resp.read().decode())
