from pathlib import Path
import json
import subprocess
import sys
from PIL import Image, ImageDraw

here = Path(__file__).resolve().parent
version = sys.argv[1] if len(sys.argv) > 1 else "v001"
assert version in {"v001", "v002", "v003"}
out = here.parent / f"outputs/full-mv-{version}"
video = out / ("听见鼓响就回家-MV-声画重剪预审-v003.mp4" if version == "v003" else f"听见鼓响就回家-MV-全曲预审-{version}.mp4")
ff = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins")
probe = json.loads(subprocess.check_output([str(ff / "ffprobe.exe"), "-v", "error",
    "-show_streams", "-show_format", "-of", "json", str(video)]))
streams = probe["streams"]
assert len([s for s in streams if s["codec_type"] == "video"]) == 1
assert len([s for s in streams if s["codec_type"] == "audio"]) == 1
assert 126.6 <= float(probe["format"]["duration"]) <= 126.9
(out / "technical-review.json").write_text(json.dumps(probe, ensure_ascii=False, indent=2), encoding="utf-8")

frames = out / "review-frames"
frames.mkdir(exist_ok=True)
for i, t in enumerate(range(2, 127, 5)):
    path = frames / f"{i:02d}-{t:03d}s.jpg"
    subprocess.run([str(ff / "ffmpeg.exe"), "-y", "-v", "error", "-ss", str(t),
                    "-i", str(video), "-frames:v", "1", "-vf", "scale=320:180",
                    str(path)], check=True)
paths = sorted(frames.glob("*.jpg"))
for page, batch_start in enumerate(range(0, len(paths), 15), 1):
    batch = paths[batch_start:batch_start+15]
    sheet = Image.new("RGB", (320*3, 210*5), "#222222")
    draw = ImageDraw.Draw(sheet)
    for i, path in enumerate(batch):
        x, y = (i%3)*320, (i//3)*210
        sheet.paste(Image.open(path).convert("RGB"), (x, y+24))
        draw.text((x+5, y+4), path.stem, fill="white")
    sheet.save(out / f"contact-{page:02d}.jpg", quality=90)
print(video, "technical pass", len(paths), "sample frames", flush=True)
