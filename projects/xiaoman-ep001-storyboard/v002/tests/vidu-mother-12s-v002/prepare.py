"""Repackage supplied source crops only; no image synthesis or remote operations."""
from pathlib import Path
import json,hashlib,shutil
from PIL import Image,ImageDraw,ImageFont,ImageOps
B=Path(__file__).resolve().parent; A=B/'assets'; A.mkdir(exist_ok=True)
OLD=B.parent/'vidu-mother-12s-v001'
X=Path('C:/Users/76797/Desktop/chatgpt/xiaoman-onstage')
scene=X/'production/03-art/scenes/EP001-SC02-tailor/v002/SC02-MASTER-C002.png'
cast=X/'production/03-art/V008-art-direction/v001/NEW-CAST-C001.png'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
shutil.copy2(scene,A/'01-scene.png')
shutil.copy2(OLD/'assets/02-xiaoman.png',A/'02-xiaoman.png')
src=Image.open(cast).convert('RGB')
face=src.crop((25,65,377,350)); body=src.crop((65,440,335,920))
card=Image.new('RGB',(1600,1200),'#eee9e1'); d=ImageDraw.Draw(card)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
d.text((35,20),'许桂兰 / 同一人的面部与当前服装参考',font=font(36),fill='#283946')
fc=ImageOps.contain(face,(700,850)); card.paste(fc,(40,140))
bc=ImageOps.contain(body,(700,970)); card.paste(bc,(860,110))
d.text((40,1095),'表情按本镜：受伤而克制；原图小花布不作为本镜持物依据。',font=font(29),fill='#283946')
d.text((40,1150),'Source: NEW-CAST-C001 / left column only / no face or costume regenerated',font=font(24),fill='#283946')
card.save(A/'03-mother.png')
Image.open(scene).crop((425,382,1190,493)).save(A/'04-fabric-held.png')
for name in ['05-state-diagram.png','06-shot-plan.png']: shutil.copy2(OLD/'assets'/name,A/name)
prompt=(OLD/'prompt.txt').read_text(encoding='utf-8')
prompt=prompt.replace('图1是旧裁缝铺，只参考场景、木长案、左窗和光线','图1是用户指定SC02-MASTER-C002裁缝铺，只参考正面木长案、左侧红窗、后墙缝纫机、右侧柜子和侧台电子秤及秋日光线')
prompt=prompt.replace('母亲在画面左侧长案后，小满在画面右侧靠近长案。','以图1门口看向长案的方向为基准，母亲在画面偏左、长案后侧，小满在画面右侧长案近端；两人站在长案两侧，不压入缝纫机工作台。')
prompt=prompt.replace('表情服从本镜演出，不复制参考笑容','表情服从本镜演出，不复制参考笑容，原人物卡中的小花布不进入本镜，母亲右手只接触桌布B')
(B/'prompt.txt').write_text(prompt,encoding='utf-8')
settings=json.loads((OLD/'settings.json').read_text(encoding='utf-8')); settings['status']='HOLD: user paused after wrong scene; local corrected reference review only'; settings['quote_credits']=None; settings['previous_quote_credits']=72; settings['submitted']=False
(B/'settings.json').write_text(json.dumps(settings,ensure_ascii=False,indent=2),encoding='utf-8')
manifest={'selection_source':'用户2026-11-30提供C002场景与NEW-CAST-C001角色板','scene':{'path':str(scene),'sha256':sha(scene),'local_copy_identical':sha(scene)==sha(A/'01-scene.png')},'mother':{'path':str(cast),'sha256':sha(cast),'face_crop_px':[25,65,377,350],'body_crop_px':[65,440,335,920],'excluded_roles':['赵守义','韩野','陈阿姨'],'transforms':'crop and scale only; source faces/costume unchanged'},'upload_order':[{'order':i+1,'path':str(p.relative_to(B)),'sha256':sha(p),'dimensions':Image.open(p).size} for i,p in enumerate(sorted(A.glob('*.png')))],'limitations':['small source floral cloth remains visible in costume crop; explicitly excluded as action prop','XM flashback full costume not approved, upper-body test only','fabric B still test schematic/text candidate','no Vidu uploads or submissions']}
(B/'input-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
preview=Image.new('RGB',(2400,1500),'#f2eee5'); dr=ImageDraw.Draw(preview)
dr.text((35,15),'12秒测试包 v002 / 用户指定场景 + 母亲来源裁切',font=font(38),fill='#283946')
preview.paste(Image.open(scene).resize((1400,788)),(30,100))
preview.paste(ImageOps.contain(card,(900,1000)),(1470,100))
dr.text((35,930),'图1：SC02-MASTER-C002，原件直接复制；不采用C004。',font=font(30),fill='#283946')
dr.text((35,990),'图3：NEW-CAST-C001最左列许桂兰；其他三人不入本镜参考。',font=font(30),fill='#283946')
dr.text((35,1050),'只重新打包、裁切和缩放；未重绘脸或服装。小满身份暂沿用现有引用。',font=font(30),fill='#283946')
dr.text((35,1110),'状态：保持暂停，未上传素材、未提交Vidu生成。',font=font(32),fill='#283946')
preview.save(B/'preview.png')
print('Prepared corrected pack. Scene bytes identical:',manifest['scene']['local_copy_identical'])
