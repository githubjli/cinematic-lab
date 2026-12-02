from pathlib import Path
import subprocess
from PIL import Image, ImageDraw

here = Path(__file__).resolve().parent
out = here.parent / "outputs/drum-motion-reference-v001"
out.mkdir(parents=True, exist_ok=True)
ff = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe")
for name, duration, step in (("34", 84, 4), ("35", 19, 1)):
    source = Path(f"C:/Users/76797/Downloads/stodownload ({name}).mp4")
    frames = out / f"source-{name}-frames"
    frames.mkdir(exist_ok=True)
    times = range(0, duration, step)
    for i, t in enumerate(times):
        frame = frames / f"{t:03d}s.jpg"
        subprocess.run([str(ff), "-y", "-v", "error", "-ss", str(t), "-i", str(source),
                        "-frames:v", "1", "-vf", "scale=288:512", str(frame)], check=True)
    paths = sorted(frames.glob("*.jpg"))
    for page, start in enumerate(range(0, len(paths), 12), 1):
        sheet = Image.new("RGB", (288*4, 540*3), "#242424")
        draw = ImageDraw.Draw(sheet)
        for j, path in enumerate(paths[start:start+12]):
            x, y = (j%4)*288, (j//4)*540
            sheet.paste(Image.open(path).convert("RGB"), (x, y+24))
            draw.text((x+6, y+5), f"{name} / {path.stem}", fill="white")
        sheet.save(out / f"source-{name}-contact-{page:02d}.jpg", quality=90)
        print(out / f"source-{name}-contact-{page:02d}.jpg", flush=True)

# Fine interval for the one-person action phrase at the start of source 35.
fine = out / "source-35-frames"
paths = [fine / f"{str(round(i * .25, 2)).replace('.', 'p')}.jpg" for i in range(1, 16)]
paths = [p for p in paths if p.exists()]
sheet = Image.new("RGB", (288*4, 540*4), "#242424")
draw = ImageDraw.Draw(sheet)
for j, path in enumerate(paths):
    x, y = (j%4)*288, (j//4)*540
    sheet.paste(Image.open(path).convert("RGB"), (x, y+24))
    draw.text((x+6, y+5), path.stem, fill="white")
sheet.save(out / "source-35-quartersecond-00-04.jpg", quality=90)

for name, source, duration, step in (
    ("big-01", Path("C:/Users/76797/Downloads/179621453210469768.mp4"), 26, 2),
    ("big-02", Path("C:/Users/76797/Downloads/stodownload (37).mp4"), 66, 4),
):
    frames = out / f"{name}-frames"
    frames.mkdir(exist_ok=True)
    for t in range(0, duration, step):
        frame = frames / f"{t:03d}s.jpg"
        subprocess.run([str(ff), "-y", "-v", "error", "-ss", str(t), "-i", str(source),
                        "-frames:v", "1", "-vf", "scale=384:216:force_original_aspect_ratio=decrease,pad=384:216:(ow-iw)/2:(oh-ih)/2",
                        str(frame)], check=True)
    paths = sorted(frames.glob("*.jpg"))
    for page, start in enumerate(range(0, len(paths), 16), 1):
        sheet = Image.new("RGB", (384*4, 244*4), "#242424")
        draw = ImageDraw.Draw(sheet)
        for j, path in enumerate(paths[start:start+16]):
            x, y = (j%4)*384, (j//4)*244
            sheet.paste(Image.open(path).convert("RGB"), (x, y+24))
            draw.text((x+6, y+5), f"{name} / {path.stem}", fill="white")
        sheet.save(out / f"{name}-contact-{page:02d}.jpg", quality=90)
        print(out / f"{name}-contact-{page:02d}.jpg", flush=True)
