from pathlib import Path
from PIL import Image, ImageDraw

project = Path(__file__).resolve().parent.parent
assets = project / "assets"
items = [
    ("RIDGE V001 / fragmented microtexture", assets / "chatgpt-v001/BG03-LOESS-RIDGE-ROAD-C001.png"),
    ("RIDGE V002 / broad landform masses", assets / "style-rebuild-v002/BG03-RIDGE-STYLIZED-C001.png"),
    ("DRUM V001 / five small faces", assets / "chatgpt-v001/KF-STORY04-DRUM-TROUPE-C001.png"),
    ("DRUM V002 / two readable faces", assets / "style-rebuild-v002/CHV04-DRUM-TWO-SHOT-C001.png"),
]
sheet = Image.new("RGB", (1600, 1000), "#1d1b19")
draw = ImageDraw.Draw(sheet)
for i, (label, path) in enumerate(items):
    x, y = (i % 2) * 800, (i // 2) * 500
    im = Image.open(path).convert("RGB").resize((800, 450), Image.Resampling.LANCZOS)
    sheet.paste(im, (x, y + 32))
    draw.text((x + 8, y + 8), label, fill="white")
out = project / "outputs/style-rebuild-v002"
out.mkdir(parents=True, exist_ok=True)
sheet.save(out / "v001-v002-comparison.jpg", quality=92)
print(out / "v001-v002-comparison.jpg")
