from pathlib import Path
import subprocess,json,hashlib,re
from PIL import Image,ImageDraw,ImageFont
B=Path(__file__).resolve().parent; files=list((B/'results').rglob('*.mp4'))
assert files,'No delivered MP4 yet'
p=max(files,key=lambda x:x.stat().st_size)
ff='C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe';probe=ff.replace('ffmpeg.exe','ffprobe.exe')
meta=json.loads(subprocess.check_output([probe,'-v','error','-show_streams','-show_format','-of','json',str(p)]))
rv=B/'review';rv.mkdir(exist_ok=True);fr=rv/'frames';fr.mkdir(exist_ok=True)
subprocess.run([ff,'-hide_banner','-loglevel','error','-y','-i',str(p),'-vf','fps=4','-q:v','2',str(fr/'f-%03d.jpg')],check=True)
frames=sorted(fr.glob('f-*.jpg')); font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',19)
for start in range(0,len(frames),16):
 im=Image.new('RGB',(1440,928),'#eeeeee');d=ImageDraw.Draw(im)
 for j,x in enumerate(frames[start:start+16]):
  xx=(j%4)*360;yy=(j//4)*232;im.paste(Image.open(x).resize((360,203)),(xx,yy+27));d.text((xx+6,yy+2),f'{(start+j)/4:.2f}s',font=font,fill='black')
 im.save(rv/f'contact_{start//16+1:02d}.jpg')
streams=meta['streams'];v=next(x for x in streams if x['codec_type']=='video');aud=[x for x in streams if x['codec_type']=='audio']
audio_stats=None
if aud:
 r=subprocess.run([ff,'-hide_banner','-i',str(p),'-vn','-af','volumedetect','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace')
 audio_stats={key:(re.search(key+r':\s*([^\r\n]+)',r.stderr).group(1) if re.search(key+r':\s*([^\r\n]+)',r.stderr) else 'unknown') for key in ['mean_volume','max_volume']}
 (rv/'audio-stats.txt').write_text(r.stderr,encoding='utf-8')
r=subprocess.run([ff,'-hide_banner','-loglevel','error','-i',str(p),'-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace')
cuts=subprocess.run([ff,'-hide_banner','-i',str(p),'-vf',"select='gt(scene,0.18)',showinfo",'-an','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace')
cut_times=[float(x) for x in re.findall(r'pts_time:([0-9.]+)',cuts.stderr)]
(B/'cut-candidates.json').write_text(json.dumps({'threshold':.18,'candidate_seconds':cut_times,'claim':'scene-change candidates, checked against sampling; not automatically certified shot boundaries'},ensure_ascii=False,indent=2),encoding='utf-8')
summary={'output':str(p.relative_to(B)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'duration_s':meta['format']['duration'],'video':{k:v.get(k) for k in ['codec_name','width','height','avg_frame_rate','nb_frames']},'audio_streams':len(aud),'audio_stats':audio_stats,'decode_exit_code':r.returncode,'requested':{'duration_s':12,'resolution':'1080p','aspect_ratio':'16:9','audio':True},'frame_review':'4fps samples, not continuous motion or dialogue listening approval'}
(B/'technical-review.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False))
