from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
NAMES = ["LS01-RIVER", "LS02-RIDGE", "LS03-FIELD", "LS04-GREEN",
         "LS05-HARVEST", "LS06-LANE", "LS07-SQUARE", "LS08-THRESHOLD"]
OUT = HERE / "landscape-review"
OUT.mkdir(exist_ok=True)
for frame in ("01", "03", "05"):
    sheet = Image.new("RGB", (480 * 2, 294 * 4), "#222222")
    draw = ImageDraw.Draw(sheet)
    for i, name in enumerate(NAMES):
        image = Image.open(HERE / "landscape-runs" / name / "frames" / f"{frame}.jpg").convert("RGB")
        x, y = (i % 2) * 480, (i // 2) * 294
        sheet.paste(image, (x, y + 24))
        draw.text((x + 5, y + 4), f"{name} approx {int(frame)-0.5}s", fill="white")
    sheet.save(OUT / f"contact-{frame}.jpg", quality=90)
    print(OUT / f"contact-{frame}.jpg", flush=True)
