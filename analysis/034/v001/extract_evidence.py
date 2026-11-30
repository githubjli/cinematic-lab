from pathlib import Path
import subprocess,json,hashlib,shutil
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[3]; REF=ROOT/'references/034'; REF.mkdir(parents=True,exist_ok=True)
src=Path('C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/video/2026-11/8c1c1725e6ca4c9a1a9374564d6fde2e.mp4')
dst=REF/'source.mp4'
if not dst.exists(): shutil.copy2(src,dst)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(src)==sha(dst)
ff='C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe'
probe=ff.replace('ffmpeg.exe','ffprobe.exe')
meta=json.loads(subprocess.check_output([probe,'-v','error','-show_streams','-show_format','-of','json',str(dst)]))
(REF/'provenance.json').write_text(json.dumps({'source':str(src),'local':str(dst),'sha256':sha(src),'bytes':src.stat().st_size,'probe':meta},ensure_ascii=False,indent=2),encoding='utf-8')
frames=REF/'frames'; frames.mkdir(exist_ok=True)
subprocess.run([ff,'-hide_banner','-loglevel','error','-y','-i',str(dst),'-vf','fps=1/3','-q:v','2',str(frames/'sample-%03d.jpg')],check=True)
files=sorted(frames.glob('sample-*.jpg')); font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',20)
for start in range(0,len(files),16):
    im=Image.new('RGB',(1440,2048),'#eeeeee'); d=ImageDraw.Draw(im)
    for j,p in enumerate(files[start:start+16]):
        x=(j%4)*360; y=(j//4)*512
        im.paste(Image.open(p).resize((360,480)),(x,y+30))
        d.text((x+8,y+3),f'{(start+j)*3:03d}s',font=font,fill='black')
    im.save(REF/f'contact_{start//16+1:02d}.jpg')
print('Frames',len(files),'contacts',(len(files)+15)//16)
