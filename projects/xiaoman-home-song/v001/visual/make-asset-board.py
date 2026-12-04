"""Local source/reference board; images are references, not generated final shots."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

project=Path(__file__).resolve().parents[1]
source=Path('C:/Users/76797/Desktop/chatgpt/xiaoman-onstage/projects/homecoming/v005/01-inputs/assets')
refs=project/'visual/refs'
items=[
 ('01 归路 / 地理母版',source/'scenes/RETURN.png','山路、村庄，开篇尺度'),
 ('02 小满 / 身份母版',source/'characters/XM-HOME.png','红短外套；归途换装待锁'),
 ('03 巷口 / 练鼓参考',refs/'drum-crowd-52s.jpg','只借动作气氛，不继承人物身份'),
 ('04 母亲 / 等候',source/'characters/MOTHER-WORK.png','门内听见脚步，转身'),
 ('05 家门 / 空间母版',source/'scenes/VILLAGE.png','门口轴线；红绸只挂一半'),
 ('06 鼓点 / 手部节奏',refs/'drum-58s.jpg','练习状态，不做盛大庆典'),
]
W,H=1800,1140
im=Image.new('RGB',(W,H),'#f3ece0')
d=ImageDraw.Draw(im)
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',26)
small=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',17)
for i,(title,path,note) in enumerate(items):
    col,row=i%3,i//3
    x,y=24+col*592,24+row*556
    d.rounded_rectangle((x,y,x+568,y+530),radius=12,fill='#ffffff',outline='#d5c5b4',width=2)
    src=Image.open(path).convert('RGB')
    fitted=ImageOps.fit(src,(536,400),method=Image.Resampling.LANCZOS,centering=(0.5,0.4))
    im.paste(fitted,(x+16,y+16))
    d.text((x+16,y+426),title,font=font,fill='#3a302c')
    d.text((x+16,y+477),note,font=small,fill='#735e52')
out=project/'visual/asset-board-v001.jpg'
im.save(out,quality=92)
print(out)
