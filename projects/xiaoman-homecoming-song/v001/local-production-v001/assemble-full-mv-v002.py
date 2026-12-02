"""Assemble the complete v002 local MV candidate with a big-drum escalation."""
from pathlib import Path
import hashlib
import json
import math
import subprocess

here = Path(__file__).resolve().parent
project = here.parent
ff = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins")
song = Path("C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3")
out = project / "outputs/full-mv-v002"
pieces = out / "pieces"
pieces.mkdir(parents=True, exist_ok=True)

# Preserve v001 source choices except the explicit replacements below.
# CHV09 is a choreography exploration: no confirmed mallet-to-drum contact.
edl = [
    ("landscape", "LS01-RIVER", 124),
    ("landscape", "LSB01-RIVER", 124),
    ("landscape", "LSC01-RIVER-LOW", 72),  # later frames shift to sunset too quickly
    ("landscape", "LSV09-RIDGE-STYLIZED", 124),
    ("character", "CHV01-RETURN-RIDGE", 124),
    ("landscape", "LSB02-RIDGE", 124),
    ("landscape", "LS04-GREEN", 124),
    ("character", "CHV02-RETURN-GREEN", 124),
    ("character", "CHV06-RETURN-GREEN-CONT", 124),
    ("landscape", "LSB04-GREEN", 124),
    ("landscape", "LS05-HARVEST", 124),
    ("harvest", "HV01-WIDE", 124),
    ("harvest", "HV02-MEDIUM", 124),
    ("landscape", "LSB05-HARVEST", 124),
    ("landscape", "LS06-LANE", 124),
    ("character", "CHV03-RETURN-LANE", 124),
    ("landscape", "LSB06-LANE", 124),
    ("character", "CHV10-BIG-DRUM-SINGLE", 80),  # cut soon after visible impact; rebound not reliable
    ("character", "CHV09-DRUM-LOW-LUNGE", 80),
    ("character", "CHV08-DRUM-TWO-SHOT", 124),
    ("character", "CHV05-HANDOFF", 124),
    ("character", "CHV07-HANDOFF-CONT", 124),
    ("landscape", "LSB07-SQUARE", 124),
    ("landscape", "LS08-THRESHOLD", 124),
    ("landscape", "LSB08-THRESHOLD", 124),
]
assert len(edl) == 25
target_total = 3041  # 126.708 s at 24 fps; original song is 126.720 s.
delta = target_total - sum(item[2] for item in edl)
if delta >= 0:
    targets = [item[2] + delta // len(edl) + (i < delta % len(edl)) for i, item in enumerate(edl)]
else:
    trim = -delta
    targets = [item[2] - trim // len(edl) - (i < trim % len(edl)) for i, item in enumerate(edl)]
assert sum(targets) == target_total

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

manifest = []
concat = []
cursor = 0
for i, ((kind, name, source_frames), target_frames) in enumerate(zip(edl, targets), 1):
    run = here / f"{kind}-runs" / name
    src = run / "candidate.mp4"
    assert src.exists(), f"Missing motion clip: {src}"
    piece = pieces / f"{i:02d}-{name}.mp4"
    ratio = target_frames / source_frames
    vf = (f"trim=start_frame=0:end_frame={source_frames},"
          f"setpts=(PTS-STARTPTS)*{ratio:.9f},fps=24,"
          "tpad=stop_mode=clone:stop_duration=0.5,"
          "scale=1024:576:flags=lanczos,format=yuv420p")
    subprocess.run([str(ff / "ffmpeg.exe"), "-y", "-v", "error", "-i", str(src),
                    "-an", "-vf", vf, "-frames:v", str(target_frames),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", "24", str(piece)], check=True)
    concat.append(f"file '{piece.as_posix()}'")
    manifest.append({"index": i, "type": kind, "shot": name, "source": str(src),
                     "source_sha256": sha(src), "used_source_frames": source_frames,
                     "output_frames": target_frames, "start_seconds": cursor / 24,
                     "end_seconds": (cursor + target_frames) / 24,
                     "piece": str(piece), "piece_sha256": sha(piece)})
    cursor += target_frames
    print(i, name, f"{cursor/24:.3f}s", flush=True)

list_file = out / "concat.txt"
list_file.write_text("\n".join(concat) + "\n", encoding="utf-8")
silent = out / "full-mv-v002-silent.mp4"
subprocess.run([str(ff / "ffmpeg.exe"), "-y", "-v", "error", "-f", "concat", "-safe", "0",
                "-i", str(list_file), "-c", "copy", str(silent)], check=True)
final = out / "听见鼓响就回家-MV-全曲预审-v002.mp4"
subprocess.run([str(ff / "ffmpeg.exe"), "-y", "-v", "error", "-i", str(silent), "-i", str(song),
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                "-t", "126.72", "-movflags", "+faststart", str(final)], check=True)
meta = {"source_song": str(song), "song_sha256": sha(song), "song_duration_seconds": 126.72,
        "fps": 24, "target_frames": target_total, "video_duration_seconds": target_total / 24,
        "output": str(final), "output_sha256": sha(final), "edl": manifest,
        "visual_status": "pending full realtime director review",
        "audio_policy": "original supplied song only; generated clip audio discarded"}
(out / "assembly-manifest.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(final, flush=True)
