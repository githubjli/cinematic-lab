"""Prepare local H3 close-up candidates; no claim of phoneme-accurate lip sync."""
from pathlib import Path
from PIL import Image
import hashlib, json, shutil

here=Path(__file__).resolve().parent
project=here.parent
base=json.loads((here/'character-workflows/CHV08-DRUM-TWO-SHOT.api.json').read_text(encoding='utf-8'))
dest_dir=here/'runtime/input'
dest_dir.mkdir(parents=True,exist_ok=True)
shots=[
 ('CHV14-WOMAN-SING-VILLAGE',project/'assets/singing-closeups-v005/KF-WOMAN-VILLAGE-CLOSE-C002.png',12020514,
  "One continuous 3D animated-feature film close-up, no cuts. Preserve the exact young woman's face, braid over right shoulder, dusty rose shirt, indigo patterned vest, sunlit village lane and natural bright exposure of the supplied frame. She sings one short, tender phrase while looking toward the familiar village. Subtle natural jaw and lip opening and closing on several syllables, one breath, minimal head motion, eyes carry memory; no exaggerated mouth shape. Camera very slowly pushes in, stable eye line and face geometry. Keep the left wall naturally illuminated and clean for subtitles. No dark vignette, graphic overlay, lettering, second person, microphone or new props. No generated audio."),
 ('CHV15-WOMAN-SING-GREEN',Path('C:/Users/76797/.codex/generated_images/01a13399-2465-7b82-8bd9-47667f588eb3/exec-68408c26-47e2-4554-aedc-bf2fdfef3da7.png'),12020515,
  "One continuous 3D animated-feature film close-up, no cuts. Preserve the exact young woman's face, braid over right shoulder, dusty rose shirt, indigo patterned vest and warm green field of the supplied first frame. She sings one short, hopeful phrase with gentle, natural jaw and lip movement, then relaxes into a small smile; one soft breath, no exaggerated mouth or changing identity. Camera slowly pushes in at eye level, stable filmic lighting. Left side remains clean natural scenery for later subtitles. No dark vignette, black footer, graphic overlay, lettering, second person, microphone or new props. No generated audio."),
]
for name,src,seed,prompt in shots:
    image=Image.open(src).convert('RGB').resize((1024,576),Image.Resampling.LANCZOS)
    inp=dest_dir/f'{name}-firstframe.png'
    image.save(inp)
    wf=json.loads(json.dumps(base))
    wf['1']['inputs']['image']=inp.name
    wf['14']['inputs'].update(prompt=prompt,width=1024,height=576,length=124)
    wf['15']['inputs']['noise_seed']=seed
    wf['23']['inputs']['filename_prefix']=f'homecoming/singing-close-v005/{name}-C001'
    folder=here/'character-workflows'
    (folder/f'{name}.api.json').write_text(json.dumps(wf,ensure_ascii=False,indent=2),encoding='utf-8')
    (folder/f'{name}.prompt.txt').write_text(prompt,encoding='utf-8')
    (folder/f'{name}.input.json').write_text(json.dumps({'source':str(src),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
      'runtime_input':str(inp),'runtime_input_sha256':hashlib.sha256(inp.read_bytes()).hexdigest(),
      'model':'MiniMax H3 FL2VA pruned int8','width':1024,'height':576,'frames':124,'fps':24,'steps':20,'seed':seed,
      'audio_conditioning':False,'lip_sync_status':'unverified visual singing candidate'},ensure_ascii=False,indent=2),encoding='utf-8')
    print(name,inp)
