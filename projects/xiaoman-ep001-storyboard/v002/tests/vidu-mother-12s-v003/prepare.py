from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import json,shutil,hashlib
B=Path(__file__).resolve().parent;A=B/'assets';A.mkdir(exist_ok=True)
ROOT=B.parents[1];old=B.parent/'vidu-mother-12s-v002'
scene=ROOT/'scenes/SC02-cinematic-v001/SC02-CINEMATIC-C002.png'
start=Path('C:/Users/76797/.codex/generated_images/01a13399-2465-7b82-8bd9-47667f588eb3/exec-ae23ff12-b3d2-4866-b264-f8ddde39f849.png')
shutil.copy2(scene,A/'01-scene.png')
for n in ['02-xiaoman.png','03-mother.png']:shutil.copy2(old/'assets'/n,A/n)
shutil.copy2(start,A/'04-start-state.png')
Image.open(scene).crop((305,475,974,715)).save(A/'05-fabric-A.png')
im=Image.open(start).convert('RGB'); f=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
board=Image.new('RGB',(2000,1290),'#f4f0e8');d=ImageDraw.Draw(board)
d.text((30,15),'SHOT FRAMING GUIDE / same starting frame crops, not finished acting keyframes',font=f(27),fill='#273541')
boxes=[(610,30,1672,628),(320,500,830,787),(170,75,845,455),(850,60,1525,440)]
labels=['0-5s XM says line, holding A','5-7s mother RIGHT palm stops on B','7-10s mother silent hurt','10-12s XM wants to retract, no words']
for i,(box,label) in enumerate(zip(boxes,labels)):
 x=25+(i%2)*990;y=80+(i//2)*600
 board.paste(ImageOps.fit(im.crop(box),(950,534)),(x,y));d.text((x,y+545),label,font=f(25),fill='#273541')
board.save(A/'06-shot-guide.png')
prompt=(old/'prompt.txt').read_text(encoding='utf-8')
prompt=prompt.replace('图1是用户指定SC02-MASTER-C002裁缝铺，只参考正面木长案、左侧红窗、后墙缝纫机、右侧柜子和侧台电子秤及秋日光线','图1是新重建的电影裁缝铺，只参考斜向中央木长案、左红窗、后墙缝纫机、右侧柜子、独立电子秤侧台和秋日窗光')
prompt=prompt.replace('图4只参考小满一直抱住的整匹未裁靛蓝底砖红花布A；图5只参考人物与两匹布的位置和支撑；图6只参考四个镜头的顺序，图5与图6是位置示意，不能进入成片，不复制其线条、文字或卡片排版。','图4是已经组合好的剧情初始状态，优先据此安排两人的位置、目光、双手、两匹布及支撑关系；图5只参考蓝底红花整匹布A的形状、织纹和花色；图6是从同一起始帧裁切出的镜位顺序示意，只约束景别和顺序，表情与动作按后面时间安排，不能输出图6的拼图、标签或文字。')
prompt=prompt.replace('以图1门口看向长案的方向为基准，母亲在画面偏左、长案后侧，小满在画面右侧长案近端；两人站在长案两侧，不压入缝纫机工作台。','以图4为剧情起点：母亲在画面左侧长案远侧，小满在画面右侧近端；保留图4可见的人物位置和支撑，镜头始终在两人轴线同一侧。')
(B/'prompt.txt').write_text(prompt,encoding='utf-8')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest={'date':'2026-11-30','start_frame_generation':{'tool':'built-in image_gen','prompt':'start-frame-prompt.txt','ordered_references':[str(scene),str(old/'assets/02-xiaoman.png'),str(old/'assets/03-mother.png')],'output_original':str(start),'sha256':sha(start),'seed':'unknown','model_internal_version':'unknown','cost':'unknown'},'upload_order':[{'order':i+1,'path':str(p.relative_to(B)),'sha256':sha(p),'dimensions':Image.open(p).size} for i,p in enumerate(sorted(A.glob('*.png')))],'limitations':['start-state is reference conditioning, not hard first-frame mode','shot guide uses initial-state crops, not new emotional end poses','flashback full costume not locked; upper-body visible reference','generated voice is test candidate, not approved XM-A continuity','anatomical mole side and hand details require output review']}
(B/'input-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
review={'scope':'manual still-image input review only','status':'GO for ONE candidate test, not final-art acceptance','checked':['new scene chosen after user approval to continue','mother left / XM right','two visible people only','XM two hands support blue-red A','mother right palm contacts separate light B on table','no duplicate blue-red A on table','window/sewing/cabinet/scale relationships recognizable'],'unverified':['dynamic holding/contact','voice/phoneme sync','full reverse-shot spatial consistency','strict anatomical mole-side identity'],'prompt_sha256':sha(B/'prompt.txt')}
(B/'INPUT-REVIEW.json').write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared six-image reviewed package:',B)
