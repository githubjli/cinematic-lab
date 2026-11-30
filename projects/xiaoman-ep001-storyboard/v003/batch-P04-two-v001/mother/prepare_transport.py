"""Transport-only JPEG derivatives; keep original references/metadata immutable."""
from pathlib import Path
from PIL import Image
import json,hashlib,shutil
B=Path(__file__).resolve().parent
p=B/'input-manifest.json';d=json.loads(p.read_text(encoding='utf-8'))
shutil.copy2(p,B/'input-manifest-original-png.json')
out=B/'transport';out.mkdir(exist_ok=True);pairs=[]
for item in d['upload_order']:
 src=B/item['path'];dst=out/(src.stem+'.jpg');im=Image.open(src).convert('RGB');im.save(dst,quality=94,subsampling=0)
 pairs.append({'source':item['path'],'source_sha256':item['sha256'],'submitted':str(dst.relative_to(B)),'submitted_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'dimensions':im.size,'bytes':dst.stat().st_size})
 item['path']=str(dst.relative_to(B));item['sha256']=pairs[-1]['submitted_sha256'];item['dimensions']=im.size
d['transport_derivation']={'reason':'two verified pre-task PNG put_image504 failures','operation':'RGB JPEG quality94 subsampling0, same dimensions, no crop/layout/content edit','source_preserved':True,'pairs':pairs}
p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared smaller same-dimension JPEG transport derivatives:',sum(x['bytes'] for x in pairs),'bytes')
