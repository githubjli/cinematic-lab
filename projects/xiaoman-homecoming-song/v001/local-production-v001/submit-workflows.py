from pathlib import Path
import datetime
import hashlib
import json
import sys
import urllib.request

HERE = Path(__file__).resolve().parent
kind = sys.argv[1]
names = sys.argv[2:]
assert kind in {"landscape", "character"} and names
base = "http://127.0.0.1:8197"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
stats = json.load(opener.open(base + "/system_stats", timeout=20))
argv = " ".join(stats["system"]["argv"])
assert "xiaoman-homecoming-song" in argv and "--port 8197" in argv
for name in names:
    path = HERE / f"{kind}-workflows" / f"{name}.api.json"
    run = HERE / f"{kind}-runs" / name
    run.mkdir(parents=True, exist_ok=True)
    guard = run / "submission.json"
    assert not guard.exists(), f"Previous submission exists: {guard}"
    data = path.read_bytes()
    guard.write_text(json.dumps({
        "state": "attempting", "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "workflow_sha256": hashlib.sha256(data).hexdigest(),
    }, indent=2), encoding="utf-8")
    request = urllib.request.Request(base + "/prompt", json.dumps({
        "prompt": json.loads(data), "client_id": f"xiaoman-homecoming-{kind}-v001"
    }).encode(), {"Content-Type": "application/json"})
    try:
        response = json.load(opener.open(request, timeout=60))
    except Exception as exc:
        response = {"state": "error", "error": repr(exc)}
    guard.write_text(json.dumps(response, ensure_ascii=False, indent=2), encoding="utf-8")
    print(name, json.dumps(response, ensure_ascii=False), flush=True)
    if not response.get("prompt_id"):
        break
