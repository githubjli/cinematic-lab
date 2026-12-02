from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import urllib.request

HERE = Path(__file__).resolve().parent
RUNTIME = HERE / "runtime"
FF = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins")
kind = sys.argv[1]
names = sys.argv[2:]
assert kind in {"landscape", "character"} and names
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
for name in names:
    run = HERE / f"{kind}-runs" / name
    sub = json.loads((run / "submission.json").read_text(encoding="utf-8"))
    pid = sub["prompt_id"]
    history = json.load(opener.open(f"http://127.0.0.1:8197/history/{pid}", timeout=20))[pid]
    (run / "history.json").write_text(json.dumps(history, ensure_ascii=False, indent=2), encoding="utf-8")
    status = history.get("status", {}).get("status_str")
    assert status == "success", f"{name}: {status}"
    videos = [v for node in history.get("outputs", {}).values() for values in node.values()
              if isinstance(values, list) for v in values
              if isinstance(v, dict) and v.get("filename", "").endswith(".mp4")]
    assert len(videos) == 1, f"{name}: expected one mp4, got {videos}"
    v = videos[0]
    src = RUNTIME / "output" / v.get("subfolder", "") / v["filename"]
    dest = run / "candidate.mp4"
    shutil.copy2(src, dest)
    probe = json.loads(subprocess.check_output([str(FF / "ffprobe.exe"), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(dest)]))
    (run / "technical-review.json").write_text(json.dumps({
        "file": str(dest), "sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
        "probe": probe, "visual_status": "pending review",
        "audio_status": "generated environment candidate; final MV uses original song",
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    frames = run / "frames"
    frames.mkdir(exist_ok=True)
    subprocess.run([str(FF / "ffmpeg.exe"), "-y", "-v", "error", "-i", str(dest),
                    "-vf", "fps=1,scale=480:-1", str(frames / "%02d.jpg")], check=True)
    print(name, dest.stat().st_size, flush=True)
