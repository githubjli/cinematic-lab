from pathlib import Path
import subprocess
from PIL import Image,ImageDraw,ImageFont,ImageOps
ROOT=Path(__file__).resolve().parents[3]; REF=ROOT/'references/034'
ff='C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe'
items=[(0,'认真贴符','主角相信自己能收妖，制造反差'),(27,'世界规则','替妖扛雷：用一个例子展示职业变化'),(36,'远行与愿望','祖辈离开，孩子进入寻人的情感线'),(80,'发现与靠近','看对象，再看孩子的判断与反应'),(102,'空间与关系','公堂位置明确后，切人物近景'),(141,'符纸与食物','孩子防备，对方接待，关系错位'),(180,'孩子所知','先讲出愿望，再揭示知情者的信息'),(211,'接触交接','给出→双方接触→接过→反应'),(240,'安顿与停顿','从公堂转入小屋，为入睡降低节奏'),(265,'照料行为','漏水→看见水滴→接水，温柔落到动作'),(304,'递信过渡','孩子睡去，视角转到知情者'),(312,'延迟揭示','名册圈记重释前文；完整含义仍待全剧')]
im=Image.new('RGB',(2040,1450),'#f3efe6'); d=ImageDraw.Draw(im)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
d.text((30,20),'案例034 / 《妖怪衙门》第二集 / 分镜技巧证据看板',font=font(34),fill='#1d2935')
d.text((30,70),'原片采样与研究标注；时间为抽样位置。并非作者分镜原件、准确提示词或完整运动审查。',font=font(22),fill='#52616c')
for i,(t,title,note) in enumerate(items):
    p=REF/'details'/f'{t:03d}.jpg'; p.parent.mkdir(exist_ok=True)
    if not p.exists(): subprocess.run([ff,'-hide_banner','-loglevel','error','-y','-ss',str(t),'-i',str(REF/'source.mp4'),'-frames:v','1','-q:v','2',str(p)],check=True)
    x=30+(i%4)*505; y=120+(i//4)*435
    crop=Image.open(p).crop((0,0,720,400)); crop=ImageOps.fit(crop,(480,267))
    im.paste(crop,(x,y))
    d.text((x,y+277),f'{t//60:02d}:{t%60:02d}  {title}',font=font(25),fill='#1d2935')
    line=''; yy=y+318
    for ch in note:
        if font(23).getlength(line+ch)>475: d.text((x,yy),line,font=font(23),fill='#44535e'); yy+=34; line=''
        line+=ch
    d.text((x,yy),line,font=font(23),fill='#44535e')
im.save(REF/'storyboard-techniques-board.png')
print(REF/'storyboard-techniques-board.png')
