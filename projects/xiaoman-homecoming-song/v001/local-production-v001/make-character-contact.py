from pathlib import Path
from PIL import Image, ImageDraw

here = Path(__file__).resolve().parent
names = ["CHV01-RETURN-RIDGE", "CHV02-RETURN-GREEN", "CHV03-RETURN-LANE",
         "CHV04-DRUM-TROUPE", "CHV05-HANDOFF"]
out = here / "character-review"
out.mkdir(exist_ok=True)
for frame in ("01", "03", "05"):
    sheet = Image.new("RGB", (480 * 2, 294 * 3), "#222222")
    draw = ImageDraw.Draw(sheet)
    for i, name in enumerate(names):
        path = here / "character-runs" / name / "frames" / f"{frame}.jpg"
        if not path.exists():
            continue
        image = Image.open(path).convert("RGB")
        x, y = (i % 2) * 480, (i // 2) * 294
        sheet.paste(image, (x, y + 24))
        draw.text((x + 5, y + 4), f"{name} approx {int(frame)-0.5}s", fill="white")
    sheet.save(out / f"contact-{frame}.jpg", quality=90)
    print(out / f"contact-{frame}.jpg", flush=True)
