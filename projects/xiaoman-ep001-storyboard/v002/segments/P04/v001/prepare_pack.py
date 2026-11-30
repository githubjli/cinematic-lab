from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
import json,hashlib,shutil
B=Path(__file__).resolve().parent;A=B/'assets';A.mkdir(exist_ok=True)
OLD=B.parents[2]/'tests/vidu-mother-12s-v003/assets'
sources=[]
for src,dst in [('01-scene.png','01-scene.png'),('02-xiaoman.png','02-xiaoman.png'),('03-mother.png','03-mother.png'),('04-start-state.png','05-start-state.png')]:
 p=OLD/src;shutil.copy2(p,A/dst);sources.append({'source':str(p),'local':dst})
im=Image.open(A/'05-start-state.png').convert('RGB');font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
def sheet(name,items):
 out=Image.new('RGB',(1920,720),'#f2eee6');d=ImageDraw.Draw(out)
 for i,(box,label) in enumerate(items):
  crop=ImageOps.contain(im.crop(box),(920,610));out.paste(crop,(20+i*960,25));d.text((25+i*960,650),label,font=font(22),fill='#273541')
 out.save(A/name)
sheet('04-prop-state.png',[((900,455,1400,795),'A / indigo-red bolt / held by XM'),((325,500,815,785),'B / light cloth / on table under mother hand')])
sheet('06-U02-framing.png',[((830,65,1500,790),'1 / XM question / framing only, reset expression'),((245,80,900,790),'2 / mother reply / not yet hurt, framing only')])
files=sorted(A.glob('*.png'));preview=Image.new('RGB',(1800,1500),'#ece9e2');d=ImageDraw.Draw(preview)
for i,p in enumerate(files):
 x=(i%3)*600;y=(i//3)*750;thumb=ImageOps.contain(Image.open(p).convert('RGB'),(570,660));preview.paste(thumb,(x+15,y+45));d.text((x+15,y+8),p.name,font=font(24),fill='#273541')
preview.save(B/'preview.png')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest={'date':'2026-11-30','segment':'P04','unit':'U02 proposed','state':'local prepared, not submitted','reuse_sources':sources,'upload_order':[{'order':i+1,'path':str(p.relative_to(B)),'sha256':sha(p),'dimensions':Image.open(p).size} for i,p in enumerate(files)],'transforms':'source copies and source frame crops/layout only; no new acting or pixels generated','missing':['full flashback wardrobe/back cards','U01 buyer blocking','neutral pre-hurt emotional starting pose','final read timing and quote']}
(B/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared six local references; no external calls.')
