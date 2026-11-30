"""Build annotated boards from three reviewed 3x3 sheets. No model calls.
Usage: bundled-python build_storyboard.py; optional --video --krita.
Image crops are packaging, never substitutes for image generation.
"""
from pathlib import Path
import json, hashlib, io, zipfile, subprocess, argparse
from xml.etree.ElementTree import Element, SubElement, tostring
from PIL import Image, ImageDraw, ImageFont, ImageOps
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

BASE=Path(__file__).resolve().parents[1]
REPO=BASE.parents[2]
OUT=BASE/'output'; OUT.mkdir(exist_ok=True)
FONT='C:/Windows/Fonts/msyh.ttc'
BOLD='C:/Windows/Fonts/msyhbd.ttc'
def font(n,b=False): return ImageFont.truetype(BOLD if b else FONT,n)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write_json(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def wrapped(text,f,width):
    lines=[]
    for para in text.split('\n'):
        line=''
        for ch in para:
            if f.getlength(line+ch)>width and line: lines.append(line); line=''
            line+=ch
        lines.append(line)
    return lines
def text(d,xy,s,size=22,width=800,fill='#24303b',bold=False):
    x,y=xy; f=font(size,bold)
    lines=wrapped(s,f,width)
    for line in lines: d.text((x,y),line,font=f,fill=fill); y+=size+9
    return y

# 表情、注视与起止状态是本轮导演演绎；对白保留源镜头原句。
DETAILS=[
('从赶路到被吸引，脚步停住','鞋尖/橱窗','鞋进入画面→脚掌落稳','鞋底落地作开场切点'),
('专注裁口，看到价格才迟疑','外套肩线→价签','沿肩线比划→指尖停住','手的运动将注意力引到价格'),
('猫好奇，身体仍在包内','软垫','爪抬起→抵网停止','网面限制动作，不能碰到玻璃内软垫'),
('小满短暂露笑，腰背挺起','逗号→玻璃肩线','握提手抬包→稳定停住','建立人猫关系后进入手机事件'),
('观察性的记录，动作轻快','手机取景框','举机→快门后放低','可选补镜；若删去须改EP004照片依赖'),
('得到机会的微亮，不演成功','试工通知','通知出现→两次回复→收到先来试','精确文案由后期UI替换'),
('轻松报平安，目光仍留橱窗','外套→远处','消息页退出→左手左耳接听','母亲画外，不新增视频通话窗口'),
('自信转为警觉，笑意收住','玻璃→停在空处','回应手艺→听见拖桌声','声音先带入旧事，保留问句反应'),
('价格与布料价值在她心里相接','价签','看价签→切旧铺','声桥先行，避免闪光转场泛化回忆'),
('母亲疲惫克制，收布人只谈价格','布匹/秤/手机','抚平折角→看对方报价','建立桌边轴线：母左，收布人右'),
('小满不服，母亲只想先办完','母亲→完整布匹','抱起未裁布→母亲示意放下','整匹布单独编号，不能变成成衣'),
('母亲受伤而停手；小满后悔却未道歉','母亲停手→小满嘴唇','手抚布→冻结；小满欲言又止','原镜合同含反打；本图仅母亲主关键帧'),
('回到当下，一口话卡住','远处虚点→手机','听见呼唤→吸气','保留同侧轴线和电话底声'),
('收起逞强，认真提出留布','垂眼→平视','低头→说出请求→等回应','句间留气，不演成励志宣言'),
('从内疚转为现实盘算','手机导航/余额','结束通话→手机离耳','顺序切UI；金额未知保持占位'),
('被猫提醒，微微回神','猫包前网','猫拍网→转身离窗','包口始终关闭'),
('谨慎读条件后才行动','券条件→车锁','阅读→领取→解锁','原合同含UI插入，本图为主关键帧'),
('认真确认负重，不急着骑','固定扣/车篮','猫包入前篮→行李固定后架','需后续检查车体和行李实际承载关系'),
('肩膀终于松一点，短暂自在','前方道路','进入红墙段→保持左向右','不能以随机翻转维持运动'),
('猫在网后追树影，轻巧好奇','移动光斑','视线追到边缘→转追下一片','单帧不能证明光影与行进同步'),
('开始寻址，谨慎探看','门牌→巷内','下车→推车核地址','全景重新建立行进方向'),
('不安刚起，尚不确定原因','门锁','锁闭空镜→肩后拨号','门牌与导航应一致，号码未知'),
('先不信，再强调已到门口','门锁/前方空处','听解释→短促回应→沉默','对方仅声音；电话手别跳换'),
('失落压住，重新确认地址','退款→门牌','退款出现→抬眼复核','无真实金额；手机UI后期准确制作'),
('疲惫但继续处理，未获解答','咨询窗口','发一人一猫→等待→找下一家','停在等待，接EP002宠物限制回复')]

def contracts():
    shots=json.loads((BASE/'source/EP001-director-existing-v001.json').read_text(encoding='utf-8-sig'))
    t=0
    for i,(s,v) in enumerate(zip(shots,DETAILS)):
        if s['id']=='EP001_SH050': s['audio']='手机文字：明早九点，辅助工试做，按日结。带证件。／小满回复：我到了；会改衣服。／对方：先来试。'
        if s['id']=='EP001_SH080': s['audio']='母（电话）「来收剩下的布。你走路看路。」拖桌声带入回忆。'
        s.update(expression=v[0],eyeline=v[1],state_transition=v[2],cut_and_control=v[3],
                 start_seconds=t,end_seconds=t+s['planned_seconds'],image=f"frames/{s['id']}.png",
                 interpretation='本轮导演演绎候选；非源稿逐字陈述',review='pending-visual-review')
        t+=s['planned_seconds']
    write_json(BASE/'source/shot-contracts-v001.json',shots)
    rows=['# 逐镜合同 v001','','计划160秒，非对白实测；每个编号的图是主关键帧，不等于全部起止关键姿势。','']
    for s in shots:
        rows.extend([f"## {s['id']} | {s['start_seconds']:03d}-{s['end_seconds']:03d}s | {s['camera']}",
        '',f"- 场景：{s['location']}",f"- 动作：{s['action']}",f"- 表情与视线：{s['expression']}；{s['eyeline']}",
        f"- 起止：{s['state_transition']}",f"- 声音/对白：{s['audio']}",f"- 连续性：{s['continuity']}",
        f"- 剪辑/控制：{s['cut_and_control']}",''])
    (BASE/'SHOT-CONTRACTS.md').write_text('\n'.join(rows),encoding='utf-8')
    return shots

def build(shots):
    frames=OUT/'frames'; frames.mkdir(exist_ok=True)
    sheets=[Image.open(BASE/'generated'/f'sheet-{x}-v001.png').convert('RGB') for x in 'ABC'[:(len(shots)+8)//9]]
    for i,s in enumerate(shots):
        sheet=sheets[i//9]; w,h=sheet.size; j=i%9; row,col=divmod(j,3)
        # Trim only the narrow grid gutter. The unmodified full sheet is retained.
        box=(round(col*w/3)+5,round(row*h/3)+5,round((col+1)*w/3)-5,round((row+1)*h/3)-5)
        crop=ImageOps.fit(sheet.crop(box),(960,540),method=Image.Resampling.LANCZOS)
        crop.save(frames/f"{s['id']}.png")
    pages=[]
    for p in range(0,len(shots),4):
        im=Image.new('RGB',(2400,1697),'#f3f0e9'); d=ImageDraw.Draw(im)
        text(d,(75,38),'小满登场 / 第一集《橱窗里的我》',40,2000,bold=True)
        scope='完整25镜' if len(shots)==25 else f'阶段交付：前{len(shots)}镜，其余未绘制'
        text(d,(75,98),f'导演分镜候选 v001  |  V010  |  16:9  |  {scope}  |  {p//4+1:02d}/{(len(shots)+3)//4:02d}',24,2200)
        for j,s in enumerate(shots[p:p+4]):
            col,row=j%2,j//2; x=75+col*1150; y=155+row*742
            d.rectangle((x,y,x+1090,y+698),fill='white')
            image=Image.open(frames/f"{s['id']}.png").resize((670,377))
            im.paste(image,(x+18,y+60))
            text(d,(x+18,y+12),f"{s['id']}  {s['start_seconds']:03d}-{s['end_seconds']:03d}s  /  {s['planned_seconds']}秒",25,1030,bold=True)
            ty=text(d,(x+710,y+63),'镜头｜'+s['camera'],23,350,bold=True)
            ty=text(d,(x+710,ty+12),'表情｜'+s['expression'],23,350)
            text(d,(x+710,ty+12),'视线｜'+s['eyeline'],23,350)
            ty=text(d,(x+18,y+452),'动作｜'+s['state_transition'],24,1040)
            ty=text(d,(x+18,ty+5),'对白/声音｜'+s['audio'],23,1040)
            text(d,(x+18,ty+5),'控制｜'+s['cut_and_control'],22,1040,fill='#5a6167')
        text(d,(75,1642),'候选审看：图像不证明运动通过；准确手机文字和金额须后期制作。 SH045为可选补镜。',23,2200)
        dest=OUT/f'board-page-{p//4+1:02d}.png'; im.save(dest); pages.append(dest)
    pdfdir=OUT/'pdf'; pdfdir.mkdir(exist_ok=True)
    pdf=canvas.Canvas(str(pdfdir/'xiaoman-ep001-storyboard-v001.pdf'),pagesize=(1190.55,841.89))
    pdf.setTitle('小满登场 第一集 导演分镜候选 v001')
    for p in pages: pdf.drawImage(ImageReader(str(p)),0,0,width=1190.55,height=841.89); pdf.showPage()
    pdf.save()
    # 5x5 overview, each image followed by readable compact caption.
    cols=5 if len(shots)>9 else 3; rows=(len(shots)+cols-1)//cols
    overview=Image.new('RGB',(cols*695+25,rows*515+175),'#f3f0e9'); d=ImageDraw.Draw(overview)
    labels=Image.new('RGBA',overview.size,(0,0,0,0)); ld=ImageDraw.Draw(labels)
    title=f'《橱窗里的我》 / V010 第一集 / {len(shots)}镜导演看板'
    text(d,(35,25),title,39,3400,bold=True)
    arc='橱窗吸引 → 母女通话 → 旧事刺痛 → 留布补救 → 骑行松弛 → 住处失效 → 继续寻找' if len(shots)==25 else '阶段审看：开场9镜已绘制；余16镜生成未返回。完整合同为25镜160秒。'
    text(d,(35,85),arc,26,overview.width-70)
    text(ld,(35,25),title,39,3400,bold=True)
    text(ld,(35,85),arc,26,overview.width-70)
    for i,s in enumerate(shots):
        x=35+(i%cols)*695; y=145+(i//cols)*515
        overview.paste(Image.open(frames/f"{s['id']}.png").resize((660,371)),(x,y))
        text(d,(x,y+377),f"{s['id']} | {s['start_seconds']:03d}-{s['end_seconds']:03d}s",22,660,bold=True)
        text(d,(x,y+411),s['expression'],22,650)
        text(ld,(x,y+377),f"{s['id']} | {s['start_seconds']:03d}-{s['end_seconds']:03d}s",22,660,bold=True)
        text(ld,(x,y+411),s['expression'],22,650)
    overview.save(OUT/'storyboard-overview-v001.png')
    # 25 independently movable illustration layers + raster annotation + paper layers.
    # These are paint layers, not editable text/vector layers or a native storyboard timeline.
    stack=Element('image',{'w':str(overview.width),'h':str(overview.height),'name':'EP001 分镜 看板图层'}); root=SubElement(stack,'stack')
    with zipfile.ZipFile(OUT/'storyboard-layered-v001.ora','w') as z:
        z.writestr('mimetype','image/openraster',compress_type=zipfile.ZIP_STORED)
        def layer(name,im,x=0,y=0):
            src=f'data/layer-{len(root)}.png'; buf=io.BytesIO(); im.save(buf,format='PNG'); z.writestr(src,buf.getvalue())
            SubElement(root,'layer',{'name':name,'src':src,'x':str(x),'y':str(y),'opacity':'1.0','visibility':'visible','composite-op':'svg:src-over'})
        layer('Annotations - raster, source text in JSON',labels)
        for i,s in enumerate(shots):
            layer(s['id'],Image.open(frames/f"{s['id']}.png").resize((660,371)),35+(i%cols)*695,145+(i//cols)*515)
        layer('Paper',Image.new('RGB',overview.size,'#f3f0e9'))
        z.writestr('stack.xml',tostring(stack,encoding='utf-8')); z.write(OUT/'storyboard-overview-v001.png','mergedimage.png')
    write_json(BASE/'source/artifact-manifest-v001.json',[
        {'path':str(p.relative_to(BASE)),'sha256':sha(p),'bytes':p.stat().st_size}
        for p in OUT.rglob('*') if p.is_file()])

def video(shots):
    ff=Path('C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe')
    rt=BASE/'runtime'; rt.mkdir(exist_ok=True)
    clips=[]
    for s in shots:
        im=Image.new('RGB',(1280,720),'#181d23'); im.paste(Image.open(OUT/s['image']).resize((1120,630)),(80,0))
        d=ImageDraw.Draw(im); text(d,(20,633),f"{s['id']} | {s['planned_seconds']}s | {s['camera']}",22,1240,'white')
        text(d,(20,666),s['audio'],17,1240,'white')
        path=rt/f"{s['id']}-animatic.png"; im.save(path)
        clips.append(f"file '{path.as_posix()}'\nduration {s['planned_seconds']}")
    listing=rt/'concat.txt'; listing.write_text('\n'.join(clips)+f"\nfile '{path.as_posix()}'\n",encoding='utf-8')
    subprocess.run([str(ff),'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listing),
        '-t',str(sum(s['planned_seconds'] for s in shots)),'-vf','fps=24','-c:v','libx264','-preset','fast','-crf','20',
        '-pix_fmt','yuv420p',str(OUT/f"paper-animatic-{sum(s['planned_seconds'] for s in shots)}s-silent-v001.mp4")],check=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--video',action='store_true'); ap.add_argument('--krita',action='store_true'); args=ap.parse_args()
    shots=contracts()
    missing=[x for x in 'ABC' if not (BASE/'generated'/f'sheet-{x}-v001.png').exists()]
    if missing: print('Contracts ready; waiting for generated sheets:',','.join(missing)); raise SystemExit(0)
    build(shots)
    if args.video: video(shots)
    if args.krita:
        exe=REPO/'.tools/krita-5.3.5/krita-x64-5.3.5/bin/krita.com'
        result=subprocess.run([str(exe),'--nosplash','--export','--export-filename',str(OUT/'storyboard-layered-v001.kra'),str(OUT/'storyboard-layered-v001.ora')],capture_output=True,text=True,timeout=180)
        write_json(BASE/'source/krita-board-export.json',{'returncode':result.returncode,'stdout':result.stdout,'stderr':result.stderr,'exists':(OUT/'storyboard-layered-v001.kra').exists()})
    print('Outputs:',OUT)
