from pathlib import Path
import json,hashlib
B=Path(__file__).resolve().parent;out={}
for name in ['mother','cat']:
 d=B/name;run=json.loads((d/'run.json').read_text(encoding='utf-8')) if (d/'run.json').exists() else {}
 files=list((d/'results').glob('*.mp4')) if (d/'results').exists() else []
 out[name]={'task_id':run.get('task_id'),'latest_state':run.get('latest_state',run.get('state')),'quote_credits':run.get('quote_credits'),'ok':run.get('ok'),'error':run.get('error'),'outputs':[{'path':str(p.relative_to(B)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in files],'adopted':False,'user_review':'pending'}
 if (d/'technical-review.json').exists():out[name]['technical']=json.loads((d/'technical-review.json').read_text(encoding='utf-8'))
(B/'batch-status.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False))
