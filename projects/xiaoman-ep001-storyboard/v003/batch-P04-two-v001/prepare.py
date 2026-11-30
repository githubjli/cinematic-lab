from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import json,hashlib,shutil
B=Path(__file__).resolve().parent;PROJ=B.parents[1];old=PROJ/'v002/segments/P04/v001/assets'
generated=Path('C:/Users/76797/.codex/generated_images/01a13399-2465-7b82-8bd9-47667f588eb3')
sources={'mother':generated/'exec-de1b6c66-7592-4636-b042-43f508b83e38.png','cat':generated/'exec-2fc6fa35-aaaa-495f-9af7-27861e4908dd.png'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
for name in sources:
 d=B/name;a=d/'assets';a.mkdir(exist_ok=True);shutil.copy2(sources[name],d/'generated-source.png')
 if name=='mother':
  for n in ['01-scene.png','02-xiaoman.png','03-mother.png']:shutil.copy2(old/n,a/n)
  im=Image.open(sources[name]).convert('RGB');strip=im.crop((0,435,1672,900));strip.save(a/'05-support-only.png')
  board=Image.new('RGB',(1700,740),'#f3efe8');dr=ImageDraw.Draw(board)
  for i,(box,label) in enumerate([((900,470,1400,800),'A / XM holds under both hands'),((330,510,805,785),'B / mother right hand on table cloth')]):
   c=ImageOps.contain(im.crop(box),(800,620));board.paste(c,(25+i*850,25));dr.text((25+i*850,670),label,font=font(22),fill='#253745')
  board.save(a/'04-prop-state.png')
  # Schematic positions only, not invented new acting frames.
  guide=Image.new('RGB',(1600,900),'#f3efe8');dr=ImageDraw.Draw(guide)
  dr.rectangle((260,350,1340,620),fill='#ac8b67',outline='#333',width=4)
  for x,y,label,color in [(450,240,'MOTHER / reply','#68768a'),(1150,650,'XM / question','#ded3ba')]:
   dr.ellipse((x-55,y-55,x+55,y+55),fill=color,outline='#333',width=4);dr.text((x-130,y-100),label,font=font(27),fill='#253745')
  dr.text((50,50),'BLOCKING ONLY - no facial acting reference',font=font(32),fill='#253745');dr.text((50,800),'1 XM asks, 2 mother replies. Camera stays same axis side.',font=font(29),fill='#253745');guide.save(a/'06-blocking.png')
  p=(PROJ/'v002/segments/P04/v001/prompt-U02-draft.txt').read_text(encoding='utf-8')
  p=p.replace('生成时长待读词确定，剪辑暂按9秒安排。','生成10秒候选，剪辑计划9秒，时长不够不可抢语速添词。')
  p=p.replace('图5只参考母左女右的站位、桌面与两布归属，情绪重新按本单元演，不照搬其紧张表情；图6仅参考小满近景和母亲反打的景别','图5已经裁去脸部，只参考手、桌面与两布归属，不参考表情；图6是位置示意，只参考母左女右站位和先小满后母亲的镜头顺序')
  p=p.replace('说完留对方接话的一口气。','前约6秒自然说完，留对方接话的一口气，不能压缩成一秒快语。')
  p=p.replace('母亲疲惫克制、神色平常，','后约4秒母亲疲惫克制、神色平常，')
  review={'status':'GO for one test; not final art approval','checks':['neutral identity cards primary for facial acting','new full-frame facial acting still too sad: excluded from uploaded support crop','prop support crops show distinct A/B','scene/current costumes consistent','one question then mother reply; pre-hurt state explicit'],'limits':['waist-up costumes only','support-only crop is not full composed initial frame','precise dialogue and human acting require user review']}
 else:
  shutil.copy2(PROJ/'v001/references/CAT.png',a/'01-cat-identity.png')
  shutil.copy2(PROJ/'v002/scenes/SC02-cinematic-v001/SC02-CINEMATIC-C002.png',a/'02-scene.png')
  shutil.copy2(sources[name],a/'03-cat-start.png')
  Image.open(sources[name]).crop((190,475,1410,885)).save(a/'04-basket-pad.png')
  p='''12秒，16:9，1080p，带声电影3D动画。只有一只猫逗号，无人出镜，场景是同一陕北旧裁缝铺内左红窗附近地面。
【参考职责】图1只定逗号身份：小型棕灰虎斑、琥珀眼、粉鼻、浅口鼻胸毛与固定条纹；图2只定旧铺空间、材质及左窗秋日光；图3定本镜猫窝位置和初始蜷卧，图4只定同一个低竹筐与素色软垫的形状、承托。没有猫包、项圈或人类衣服。镜头始终在屋内，篮底接地，不放上裁衣桌。
【画面动作】开头约2秒，逗号蜷在宽低竹筐的柔软素垫上晒太阳，半眯眼，尾巴自然收好。听见画外母女对话的方向传来动静（本条不重说母女台词），耳先动，轻轻一激灵，眼睛夸张睁大、抬头；随后用四爪在同一筐内站稳，前腿向前伸、肩压低、臀稍抬，完成猫的伸懒腰，动作连贯，垫随重量轻压。最后收回前爪，抬眼瞥母女方向，理所当然地眯眼。一个主要连续镜头即可，必要时只加一个面部近景，不强制四次切镜。不得人类两腿站立，前爪不穿竹筐，四肢和尾巴不增生，竹筐不翻倒、不滑动。
【内心独白】这是逗号自己的内心声音，只给观众听，母女听不见。用自然清楚普通话，困倦而夸张、带一点不以为然，完整说：“这都什么年代了，网购比制作成衣还漂亮还便宜？”约3秒开始，留足读句时间，不快读或添词。猫嘴不做人类说词口型，不边喵叫边说；内心声不来自画外小满或母亲。不要字幕、旁白解释或角色对猫回应。
【环境音】低声铺内空气感、远处秋风和轻微叶声；轻微软垫摩擦、爪压垫、竹编轻响，必要时一口短鼻息。没有实际操作的缝纫机、电子秤不响。无音乐、罐头笑声、卡通弹簧音、夸张打击乐或突然惊叫。对白清楚靠前，底噪始终轻。
【结束状态】猫仍在同一低筐软垫内，伸展完成，瞥向母女方向后半眯眼，留下可剪停顿。日光方向、身份、猫窝和房间保持一致。'''
  review={'status':'GO for one test; not final art approval','checks':['cat tabby/amber eyes/pink nose recognizably sourced','basket rests on floor, low rim and cushion supported','same red window/sewing workstation direction recognizable','clear space to rise, no duplicate cat/people','internal monologue excludes talking-mouth lip sync'],'limits':['new basket design candidate','dynamic stretch contacts not yet proven','new voice not approved; user review required']}
 (d/'prompt.txt').write_text(p,encoding='utf-8')
 manifest={'date':'2026-11-30','unit':name,'authorization':'user explicitly requested local preparation and two Vidu submissions','image_generation':{'tool':'built-in image_gen','prompt_file':'image-prompt.txt','original':str(sources[name]),'sha256':sha(sources[name]),'model':'unknown','seed':'unknown','cost':'unknown'},'upload_order':[{'order':i+1,'path':str(x.relative_to(d)),'sha256':sha(x),'dimensions':Image.open(x).size} for i,x in enumerate(sorted(a.glob('*.png')))],'prompt_sha256':sha(d/'prompt.txt')}
 (d/'input-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8');(d/'INPUT-REVIEW.json').write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared mother 6 references and cat 4 references; reviewed independently.')
