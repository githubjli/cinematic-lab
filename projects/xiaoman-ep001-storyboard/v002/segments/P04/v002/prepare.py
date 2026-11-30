from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import json,hashlib,shutil,sys
B=Path(__file__).resolve().parent;A=B/'assets';A.mkdir(exist_ok=True)
OLD=B.parent/'v001/assets';source=Path(sys.argv[1]);im=Image.open(source).convert('RGB')
for n in ['01-scene.png','02-xiaoman.png','03-mother.png']:shutil.copy2(OLD/n,A/n)
shutil.copy2(source,A/'05-start-state.png')
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
def board(name,items):
 out=Image.new('RGB',(1920,720),'#f3efe7');d=ImageDraw.Draw(out)
 for i,(box,label) in enumerate(items):
  crop=ImageOps.contain(im.crop(box),(915,605));out.paste(crop,(25+i*960,20));d.text((25+i*960,650),label,font=font(22),fill='#283946')
 out.save(A/name)
board('04-prop-state.png',[((900,455,1400,795),'A held by daughter / preserve support'),((325,500,815,785),'B on table / mother hand contact')])
board('06-U02-framing.png',[((830,65,1500,790),'1 daughter asks / not regretting yet'),((245,80,900,790),'2 mother replies / not hurt yet')])
prompt=(B.parent/'v001/prompt-U02-draft.txt').read_text(encoding='utf-8')
prompt=prompt.replace('生成时长待读词确定，剪辑暂按9秒安排。','10秒生成候选，剪辑原计划9秒，允许后期修整，不能加词凑时长。')
prompt=prompt.replace('情绪重新按本单元演，不照搬其紧张表情','采用本次修订的质问前初始表情：母亲平常疲惫，小满专注不服，尚未后悔')
prompt=prompt.replace('说完留对方接话的一口气。','预计前0至6秒让她自然说完，不抢语速，说完留对方接话的一口气；精确剪辑时点后期控制。')
prompt=prompt.replace('母亲疲惫克制、神色平常，','后约6至10秒母亲疲惫克制、神色平常，')
(B/'prompt.txt').write_text(prompt,encoding='utf-8')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest={'date':'2026-11-30','unit':'P04-U02','source_start':str(source),'source_start_sha256':sha(source),'upload_order':[{'order':i+1,'path':str(p.relative_to(B)),'sha256':sha(p),'dimensions':Image.open(p).size} for i,p in enumerate(sorted(A.glob('*.png')))],'scope':'new pre-hurt starting pose, source identity and wardrobe preserved; crops are framing guides not new acting poses','seed':'unknown','image_model_internal_version':'unknown','limits':['waist-up test, full flashback outfit/back not locked','new voices are candidates, not approved continuity voices','input image pose does not certify dynamic cloth contact']}
(B/'input-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared six-reference package and exact prompt; input review still required.')
