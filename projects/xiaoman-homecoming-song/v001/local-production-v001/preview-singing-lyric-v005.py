from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

project = Path(__file__).resolve().parent.parent
src = project / "assets/singing-closeups-v005/KF-WOMAN-VILLAGE-CLOSE-C002.png"
dest = project / "outputs/singing-closeups-v005/preview-village-lyric-C001.jpg"
dest.parent.mkdir(parents=True, exist_ok=True)
im = Image.open(src).convert("RGB").resize((1024,576), Image.Resampling.LANCZOS)
font = ImageFont.truetype("C:/Windows/Fonts/NotoSerifSC-VF.ttf", 29)
d = ImageDraw.Draw(im)
text = "小时候嫌那山路长"
for i, ch in enumerate(text):
    x,y = 47,60+i*34
    d.text((x,y), ch, font=font, anchor="lt", fill=(58,43,58), stroke_width=1, stroke_fill=(247,232,205))
im.save(dest, quality=94)
print(dest)
