from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,hashlib
B=Path(__file__).resolve().parent;S=Path('C:/Users/76797/Downloads/stodownload (30).mp4');F=Path('C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins');D=B/'frames';D.mkdir(exist_ok=True)
q=json.loads(subprocess.check_output([str(F/'ffprobe.exe'),'-v','error','-show_format','-show_streams','-of','json',str(S)]));(B/'source.json').write_text(json.dumps({'path':str(S),'sha256':hashlib.sha256(S.read_bytes()).hexdigest(),'probe':q},ensure_ascii=False,indent=2),encoding='utf-8')
subprocess.run([str(F/'ffmpeg.exe'),'-y','-v','error','-i',str(S),'-vf','fps=1/4,scale=480:-1',str(D/'%03d.jpg')],check=True)
paths=sorted(D.glob('*.jpg'))
for start in range(0,len(paths),12):
 imgs=[Image.open(p).convert('RGB') for p in paths[start:start+12]];h=max(im.height for im in imgs)+26;sheet=Image.new('RGB',(480*4,h*((len(imgs)+3)//4)),'#202020');draw=ImageDraw.Draw(sheet)
 for j,im in enumerate(imgs):x=j%4*480;y=j//4*h;sheet.paste(im,(x,y+26));draw.text((x+10,y+6),f'~{(start+j)*4+2:03d}s',fill='white')
 sheet.save(B/f'contact-{start//12+1}.jpg')
print('seconds',q['format']['duration'],'frames',len(paths))
