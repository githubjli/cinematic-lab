from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import json,hashlib,shutil
B=Path(__file__).resolve().parent; A=B/'assets'; A.mkdir(exist_ok=True)
X=Path('C:/Users/76797/Desktop/chatgpt/xiaoman-onstage')
scene=X/'production/03-art/scenes/EP001-SC02-tailor/v004/SC02-MASTER-C004.png'
xm=B.parents[2]/'v001/references/XM-ID.png'
mf=X/'production/03-art/characters/EP001-tailor-cast/v001/MOTHER-FACE-v001.png'
mb=X/'production/03-art/characters/EP001-tailor-cast/v001/MOTHER-FRONT-v001.png'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
f=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
inputs=[scene,xm,mf,mb]
shutil.copy2(scene,A/'01-scene.png')
def card(face,body,path,title):
 im=Image.new('RGB',(1600,1200),'#eee9e1'); d=ImageDraw.Draw(im)
 d.text((30,20),title,font=f(34),fill='#253747')
 # Packaging only: crop/resize existing source, no new face or costume synthesized.
 im.paste(ImageOps.contain(face,(650,1000)),(35,100))
 b=ImageOps.contain(body,(820,1000)); im.paste(b,(750,100))
 d.text((40,1135),'SAME PERSON / identity + visible costume / reference views only',font=f(24),fill='#253747')
 im.save(path)
xi=Image.open(xm).convert('RGB'); front=xi.crop((0,0,xi.width//3,xi.height//2))
card(front.crop((55,30,455,390)),front,A/'02-xiaoman.png','XM / 双辫身份与本镜可见米白上衣（腰上构图）')
card(Image.open(mf).convert('RGB'),Image.open(mb).convert('RGB'),A/'03-mother.png','MOTHER / 身份与蓝开衫、米白围裙（表情按本镜）')
si=Image.open(scene).convert('RGB'); si.crop((390,390,1110,610)).save(A/'04-fabric-held.png')
def draw_stage(path,panels=False):
 w,h=(1600,1100) if panels else (1600,900)
 im=Image.new('RGB',(w,h),'#f4f1e8'); d=ImageDraw.Draw(im)
 d.text((30,15),'SCHEMATIC ONLY - positions/actions, not visual style',font=f(32),fill='black')
 def stage(x,y,scale=1,phase=0):
  def rect(box,fill): d.rectangle(tuple(int((a*scale)+(x if i%2==0 else y)) for i,a in enumerate(box)),fill=fill,outline='#4d555c',width=3)
  rect((100,170,650,300),'#b89571')
  rect((170,190,360,250),'#e3d8bf') # mother table cloth B
  rect((550,115,710,180),'#394b6a') # girl-held folded bolt A
  for cx,name,color in [(210,'MOTHER','#53657f'),(650,'XM','#e2dccd')]:
   d.ellipse((x+(cx-32)*scale,y+50*scale,x+(cx+32)*scale,y+114*scale),fill=color,outline='black',width=3)
   rect((cx-35,114,cx+35,165),color)
   d.text((x+(cx-65)*scale,y+320*scale),name,font=f(int(24*scale)),fill='black')
  d.line((x+210*scale,y+150*scale,x+260*scale,y+210*scale),fill='#333',width=5)
  d.line((x+650*scale,y+140*scale,x+600*scale,y+175*scale),fill='#333',width=5)
  d.text((x+110*scale,y+255*scale),'B on table',font=f(int(23*scale)),fill='black')
  d.text((x+560*scale,y+185*scale),'A held',font=f(int(23*scale)),fill='black')
 if not panels:
  stage(100,100,1.65)
  d.text((40,760),'Mother screen-left / XM screen-right / camera stays same side',font=f(29),fill='black')
  d.text((40,810),'A: blue-red uncut folded bolt in XM hands. B: light table cloth under mother hand.',font=f(25),fill='black')
 else:
  titles=['0-5s XM says line, holding A','5-7s mother palm stops on B','7-10s mother hurt, silent','10-12s XM regrets, no words']
  for i,title in enumerate(titles):
   x=20+(i%2)*790;y=80+(i//2)*500
   stage(x,y,.9,i); d.text((x+20,y+390),title,font=f(25),fill='black')
 im.save(path)
draw_stage(A/'05-state-diagram.png');draw_stage(A/'06-shot-plan.png',True)
files=sorted(A.glob('*.png'))
manifest={'sources':[{'path':str(p),'sha256':sha(p)} for p in inputs],'upload_order':[{'order':i+1,'path':str(p),'sha256':sha(p),'dimensions':Image.open(p).size} for i,p in enumerate(files)],'limitations':['XM upper-body wardrobe only, no approved flashback full outfit','fabric B is light test cloth defined by schematic/text, not approved art master','storyboard is schematic plan, not returned AI rough drawings','source scene large patterned bolt transferred into XM hands at initial state; prevent duplicate bolt']}
(B/'input-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
prompt='''12秒，16:9，1080p，带中文对白与自然环境拟音的电影动画短段。全片只有成年女儿小满与她母亲两个人，收布人在画外。严格延续参考图1与人物卡的当代中国电影3D动画造型和柔和秋日窗光，不要把示意图画成影片画风。
参考顺序与职责：图1是旧裁缝铺，只参考场景、木长案、左窗和光线；图2是同一个小满的身份特写与可见米白工作上衣，不是两个人，棕黑双麻花辫、叶形耳环、清瘦成年脸，本人右眉外尾痣；图3是同一个母亲的脸和全身服装，不是两个人，低盘髻、蓝开衫、米白衬衫与围裙，表情服从本镜演出，不复制参考笑容；图4只参考小满一直抱住的整匹未裁靛蓝底砖红花布A；图5只参考人物与两匹布的位置和支撑；图6只参考四个镜头的顺序，图5与图6是位置示意，不能进入成片，不复制其线条、文字或卡片排版。
初始状态：母亲在画面左侧长案后，小满在画面右侧靠近长案。图1原来案上那匹靛蓝红花整布A已经在小满怀中，由她双手从下方持续托住，桌上不再有另一份A。母亲右手抚平桌上另一匹浅米色素净折布B，手指贴住同一折角。A和B是两件不同布。始终拍腰部以上，不展示小满未定的裤鞋。镜头不越过两人的轴线，不左右镜像人物。
0至5秒：小满中近景，仍双手托住A，急躁但不大喊，用年轻成年女性自然普通话说：“这价也卖，您做多少年都一样。”五秒内说完，句尾意识到话重了。
5至7秒：切母亲右手与B的近景，正在抚布的动作停止，指腹仍贴着布，不拿起、不甩掉，停在原折角。小满上句尾音可以自然延入，无新对白。
7至10秒：切母亲近景，她嘴闭住，眼神略垂，受伤但克制，不微笑、不吼、不夸张流泪，身体不换位。
10至12秒：切回小满近景，她嘴唇轻动一下却没有说出任何字，视线看向母亲再垂下，仍双手托住同一匹A。保持未完成道歉的停顿，不能演成和解。
声音：只有小满说上述一句中文，母亲全程无台词，低声旧铺环境，微小布料摩擦声。不要旁白，不要字幕、配乐、笑声或其他语言。说话时口型自然，母亲嘴闭合，末尾保留环境声和停顿。四镜自然硬切，不要炫技转场。
结束状态：A仍在小满双手中，母亲右手仍接触B，两人尚未和解。人物、服装、桌面、两匹布颜色与支撑关系保持稳定。'''
(B/'prompt.txt').write_text(prompt,encoding='utf-8')
(B/'settings.json').write_text(json.dumps({'type':'character2video','model_version':'3.2','transition':'pro','duration':12,'resolution':'1080p','aspect_ratio':'16:9','with_audio':True,'sample_count':1,'schedule_mode':'normal','quote_credits':72,'authorization':'用户：12秒方案开始测试；仅一条，不自动重试/换模型','voice':'generated candidate, not approved XM-A identity voice'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared six references, prompt, settings and input hashes:',B)
