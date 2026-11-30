from pathlib import Path
import json,copy,hashlib
B=Path(__file__).resolve().parent;OLD=B.parent/'v002/source/shot-contracts-v002.json';src=json.loads(OLD.read_text(encoding='utf-8'))
items=[('102A',2,'猫窝中景，日光与窗方向可读','逗号在铺软垫的低竹筐中蜷卧晒太阳','舒服半眯眼','蜷卧保持，耳朝母女声音方向','母亲上一句可画外延入；室内底声'),('102B',2,'猫近景，固定','耳动、肩背一抖、抬头，一激灵转为四爪支撑','眼睛明显睁大','蜷卧→惊醒→四爪支撑','软垫和竹编极轻响，不加人类惊叫'),('102C',6,'猫侧中景，四肢与筐边可见','在同一筐中站起，前腿撑前、肩低臀高伸懒腰','夸张、困倦而不屑','四爪支撑→向前伸展','逗号内心独白「这都什么年代了，网购比制作成衣还漂亮还便宜？」'),('102D',2,'猫面部近景，留看母女方向','伸完收回前爪，瞥母女方向后眯眼','吐槽后理所当然','伸展结束→瞥视→眯眼','内心声收尾，留旧铺底声')]
new=[]
for k,sec,camera,action,expression,state,audio in items:
 new.append({'id':'EP001_SH'+k,'scene':'B','location':'家乡旧裁缝铺／离京前回忆／左窗室内猫窝','planned_seconds':sec,'camera':camera,'action':action,'expression':expression,'state_transition':state,'audio':audio,'continuity':'棕色虎斑逗号；同一低竹筐/素软垫；猫不做人类说话口型；母女听不到内心声','source_type':'用户2026-11-30新增内容；插入位置/分镜时长为导演候选','review':'not-approved','image':None,'drawing_status':'new assets pending','reference_roles':['CAT:猫身份','SC02-CINEMATIC-C002:空间与窗光','P-BASKET-COMMA/soft pad:待绘','猫位起始状态:待绘'],'approval_check':'身份、四爪支撑与伸展、竹筐软垫接触、内心声归属与台词清楚；用户审片'})
out=[]
for s in src:
 out.append(copy.deepcopy(s))
 if s['id']=='EP001_SH100B':out.extend(new)
t=0
for i,s in enumerate(out):
 s['order']=i+1;s['start_seconds']=t;t+=s['planned_seconds'];s['end_seconds']=t;s['version']='v003';s['upstream_shot']=out[i-1]['id'] if i else None;s['downstream_shot']=out[i+1]['id'] if i+1<len(out) else None
assert len(out)==42 and t==188
assert len({s['id'] for s in out})==42
assert all(a['end_seconds']==b['start_seconds'] for a,b in zip(out,out[1:]))
(B/'shot-contracts-v003.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
(B/'revision-summary.json').write_text(json.dumps({'source':str(OLD),'source_sha256':hashlib.sha256(OLD.read_bytes()).hexdigest(),'shots':42,'planned_seconds':188,'added_seconds':12,'added_shots':[s['id'] for s in new],'insertion':'after SH100B before SH105, director proposal','user_requested_text':'这都什么年代了，网购比制作成衣还漂亮还便宜？','duration_locked':False,'video_submissions':0},ensure_ascii=False,indent=2),encoding='utf-8')
print('PASS: 42 shots, 188 planned seconds, contiguous; no media generation.')
