from pathlib import Path
import json, zipfile, io, subprocess, argparse
from xml.etree import ElementTree as ET
from PIL import Image,ImageChops,ImageStat,ImageDraw
from pypdf import PdfReader
BASE=Path(__file__).resolve().parents[1]; OUT=BASE/'output'; REVIEW=BASE/'review'; REVIEW.mkdir(exist_ok=True)
shots=json.loads((BASE/'source/shot-contracts-v001.json').read_text(encoding='utf-8'))
ap=argparse.ArgumentParser(); ap.add_argument('--partial',action='store_true'); args=ap.parse_args()
if args.partial: OUT=OUT/'partial-opening-9'; shots=shots[:9]
expected=len(shots); seconds=sum(s['planned_seconds'] for s in shots); pages_expected=(expected+3)//4
assert (expected,seconds)==((9,55) if args.partial else (25,160))
assert all(a['end_seconds']==b['start_seconds'] for a,b in zip(shots,shots[1:]))
assert len(list((OUT/'frames').glob('*.png')))==expected
for s in shots: assert Image.open(OUT/s['image']).size==(960,540)
pdf=OUT/'pdf/xiaoman-ep001-storyboard-v001.pdf'; assert len(PdfReader(pdf).pages)==pages_expected
result={'shots':expected,'planned_seconds':seconds,'pdf_pages':pages_expected,'frame_dimensions':[960,540]}
with zipfile.ZipFile(OUT/'storyboard-layered-v001.ora') as z:
    assert len(ET.fromstring(z.read('stack.xml')).findall('.//layer'))==expected+2
with zipfile.ZipFile(OUT/'storyboard-layered-v001.kra') as z:
    root=ET.fromstring(z.read('maindoc.xml')); layers=[e for e in root.iter() if e.tag.split('}')[-1]=='layer']; assert len(layers)==expected+2
    merged=Image.open(io.BytesIO(z.read('mergedimage.png'))).convert('RGB')
    merged.save(REVIEW/'krita-merged-readback.png')
    target=Image.open(OUT/'storyboard-overview-v001.png').convert('RGB')
    result['krita_layer_count']=len(layers)
    result['krita_readback_dimensions']=merged.size
    result['krita_readback_mean_absolute_pixel_error']=ImageStat.Stat(ImageChops.difference(merged,target)).mean
    assert max(result['krita_readback_mean_absolute_pixel_error'])<2
probe='C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffprobe.exe'
r=subprocess.run([probe,'-v','error','-show_streams','-show_format','-of','json',str(OUT/f'paper-animatic-{seconds}s-silent-v001.mp4')],capture_output=True,text=True,check=True)
media=json.loads(r.stdout); video=next(s for s in media['streams'] if s['codec_type']=='video')
assert (video['width'],video['height'])==(1280,720)
assert abs(float(media['format']['duration'])-seconds)<.1
assert all(s['codec_type']!='audio' for s in media['streams'])
result['animatic']={'width':video['width'],'height':video['height'],'duration':media['format']['duration'],'fps':video['avg_frame_rate'],'audio':'none'}
poppler='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/native/poppler/Library/bin/pdftoppm.exe'
prefix='partial-pdf-page' if args.partial else 'pdf-page'
subprocess.run([poppler,'-r','60','-png',str(pdf),str(REVIEW/prefix)],check=True)
pages=sorted(REVIEW.glob(prefix+'-*.png'))
contact=Image.new('RGB',(2000,4*730),'#c8c8c8')
for i,p in enumerate(pages): contact.paste(Image.open(p).resize((1000,707)),((i%2)*1000,(i//2)*730))
contact.save(REVIEW/('partial-pdf-contact.png' if args.partial else 'pdf-contact.png'))
result['status']='technical-checks-pass; manual visual/motion/audio reviews separate'
(BASE/'source'/('technical-verification-partial-v001.json' if args.partial else 'technical-verification-v001.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
