from pathlib import Path
import io,zipfile,subprocess,os,json
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parents[1]
out=P/'runtime/krita-probe'; out.mkdir(parents=True,exist_ok=True)
def png(im):
    b=io.BytesIO(); im.save(b,format='PNG'); return b.getvalue()
bg=Image.new('RGBA',(640,360),'#fbf9f1')
fg=Image.new('RGBA',(640,360),(0,0,0,0)); d=ImageDraw.Draw(fg)
d.rectangle((80,65,560,295),outline='#243a4d',width=7)
d.ellipse((250,110,390,250),fill='#d8b566')
with zipfile.ZipFile(out/'probe.ora','w') as z:
    z.writestr('mimetype','image/openraster',compress_type=zipfile.ZIP_STORED)
    z.writestr('stack.xml','<image version="0.0.3" w="640" h="360" name="Format probe"><stack><layer name="Editable marks" src="data/fg.png" opacity="1.0" composite-op="svg:src-over" visibility="visible" x="0" y="0"/><layer name="Paper" src="data/bg.png" opacity="1.0" composite-op="svg:src-over" visibility="visible" x="0" y="0"/></stack></image>')
    z.writestr('data/fg.png',png(fg)); z.writestr('data/bg.png',png(bg))
    z.writestr('mergedimage.png',png(Image.alpha_composite(bg,fg)))
root=Path(__file__).resolve().parents[4]
exe=root/'.tools/krita-5.3.5/krita-x64-5.3.5/bin/krita.com'
env=dict(os.environ)
env['XDG_CONFIG_HOME']=str(out/'config')
args=[str(exe),'--nosplash','--export','--export-filename',str(out/'probe.kra'),str(out/'probe.ora')]
r=subprocess.run(args,env=env,capture_output=True,encoding='utf-8',errors='replace',timeout=90)
(out/'conversion.log').write_text(r.stdout+'\n'+r.stderr,encoding='utf-8')
info={'args':args,'returncode':r.returncode,'kra_exists':(out/'probe.kra').exists()}
if info['kra_exists']:
    with zipfile.ZipFile(out/'probe.kra') as z:
        info['files']=z.namelist(); info['maindoc']=z.read('maindoc.xml').decode('utf-8')
(P/'source/krita-format-probe.json').write_text(json.dumps(info,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in info.items() if k not in ['files','maindoc']},ensure_ascii=False))
