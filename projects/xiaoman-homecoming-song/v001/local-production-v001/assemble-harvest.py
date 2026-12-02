from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
FF = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins")
SONG = Path("C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3")
WIDE = HERE / "harvest-runs/HV01-WIDE/candidate.mp4"
MEDIUM = HERE / "harvest-runs/HV02-MEDIUM/candidate.mp4"
OUT = PROJECT / "outputs/harvest-motion-v001"
OUT.mkdir(parents=True, exist_ok=True)
VIDEO = OUT / "HARVEST-TWO-SHOT-MUSIC-PREVIEW-v001.mp4"
SONG_START = 35.0  # provisional music slice; not a lyric or beat-locked placement
DURATION = 124 / 24 * 2

args = [str(FF / "ffmpeg.exe"), "-y", "-v", "error",
        "-i", str(WIDE), "-i", str(MEDIUM), "-ss", str(SONG_START), "-t", str(DURATION), "-i", str(SONG),
        "-filter_complex", "[0:v]setsar=1,fps=24,format=yuv420p[v0];[1:v]setsar=1,fps=24,format=yuv420p[v1];[v0][v1]concat=n=2:v=1:a=0,fade=t=in:st=0:d=0.15,fade=t=out:st=10.1:d=0.23[v]",
        "-map", "[v]", "-map", "2:a:0", "-t", str(DURATION),
        "-af", "afade=t=in:st=0:d=0.2,afade=t=out:st=10.0:d=0.33",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(VIDEO)]
subprocess.run(args, check=True)
probe = json.loads(subprocess.check_output([str(FF / "ffprobe.exe"), "-v", "error", "-show_format", "-show_streams", "-of", "json", str(VIDEO)]))
manifest = {
    "output": str(VIDEO),
    "sha256": hashlib.sha256(VIDEO.read_bytes()).hexdigest(),
    "status": "visual and music preview, not beat-locked or director approved",
    "song_source": str(SONG),
    "song_source_sha256": hashlib.sha256(SONG.read_bytes()).hexdigest(),
    "song_start_seconds": SONG_START,
    "song_selection_reason": "provisional mid-song excerpt; exact beat/lyric placement unknown",
    "shots": [
        {"name": "HV01-WIDE", "source": str(WIDE), "sha256": hashlib.sha256(WIDE.read_bytes()).hexdigest(), "in": 0, "out": 124 / 24},
        {"name": "HV02-MEDIUM", "source": str(MEDIUM), "sha256": hashlib.sha256(MEDIUM.read_bytes()).hexdigest(), "in": 124 / 24, "out": DURATION},
    ],
    "generated_environment_audio": "discarded and replaced with source song excerpt",
    "probe": probe,
}
(OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(VIDEO, VIDEO.stat().st_size, manifest["sha256"], flush=True)
