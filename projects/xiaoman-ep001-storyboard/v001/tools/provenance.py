from pathlib import Path
import json,hashlib
BASE=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=[]
for p in (BASE/'source').iterdir():
    if p.is_file() and p.name not in ['input-hashes-v001.json','artifact-manifest-v001.json']:
        files.append({'path':str(p.relative_to(BASE)),'sha256':sha(p),'bytes':p.stat().st_size})
tasks=json.loads((BASE/'source/generation-prompts-v002.json').read_text(encoding='utf-8-sig'))
for task in tasks:
    task['input_order_and_hashes']=[{'order':i+1,'path':r,'sha256':sha(Path(r))} for i,r in enumerate(task['refs'])]
result={'scope':'本地原件/提示词/参考哈希；不证明视觉或动作通过','sources':files,'generation_inputs':tasks,
        'generation_mode':'built-in image_gen','seed':'unknown','model_internal_version':'unknown','cost':'unknown'}
(BASE/'source/input-hashes-v001.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
outputs=[{'path':str(p.relative_to(BASE)),'sha256':sha(p),'bytes':p.stat().st_size}
         for sub in ['generated','output'] for p in (BASE/sub).rglob('*') if p.is_file()]
(BASE/'source/artifact-manifest-v001.json').write_text(json.dumps(outputs,ensure_ascii=False,indent=2),encoding='utf-8')
print(len(files),'source records;',len(outputs),'outputs')
