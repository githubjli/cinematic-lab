"""Use installed official CLI; never prints token; one-submit guard survives interruption."""
from pathlib import Path
import argparse,subprocess,json,os,datetime,sys,hashlib
sys.stdout.reconfigure(encoding='utf-8')
B=Path(__file__).resolve().parent; RT=B/'runtime'; RT.mkdir(exist_ok=True)
EXE=Path('C:/Users/76797/AppData/Roaming/npm/node_modules/vidu-cli/bin/vidu-cli.exe')
env=dict(os.environ); env['HTTPS_PROXY']='http://localhost:15236';env['HTTP_PROXY']='http://localhost:15236';env.pop('VIDU_DEBUG',None)
def save(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
def run(args,label):
 r=subprocess.run([str(EXE),*args],capture_output=True,encoding='utf-8',errors='replace',env=env)
 (RT/(label+'-stdout.json')).write_text(r.stdout,encoding='utf-8'); (RT/(label+'-stderr.log')).write_text(r.stderr,encoding='utf-8')
 try: data=json.loads(r.stdout)
 except json.JSONDecodeError: data={'ok':False,'error':{'message':'non-JSON CLI output; inspect local runtime'}}
 return r.returncode,data
def find_task(d):
 if isinstance(d,dict):
  if d.get('task_id'): return str(d['task_id'])
  for v in d.values():
   t=find_task(v)
   if t:return t
 return None
params=['--type','character2video','--model-version','3.2','--duration','10','--resolution','1080p','--aspect-ratio','16:9','--transition','pro','--with-audio','--sample-count','1','--schedule-mode','normal','--codec','h265']
ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['quote','submit','resume-upload','resume-jpeg-upload','get','inspect','wait']);a=ap.parse_args()
if a.mode=='quote':
 code,d=run(['task','cost',*params],'quote'); save(B/'quote.json',d);print(json.dumps(d,ensure_ascii=False));raise SystemExit(code)
if a.mode in ['submit','resume-upload','resume-jpeg-upload']:
 assert (B/'INPUT-REVIEW.json').exists(),'Inputs require recorded review before upload.'
 q=json.loads((B/'quote.json').read_text(encoding='utf-8')); assert q.get('can_submit') and q.get('cost_credits',99999)<=60,'Quote exceeds this one-test quote guard.'
 guard=RT/'submit-attempt.json'
 if a.mode in ['resume-upload','resume-jpeg-upload']:
  previous=json.loads((B/'run.json').read_text(encoding='utf-8'))
  assert previous.get('task_id') is None and previous.get('error',{}).get('step')=='put_image','Only recover verified pre-task image upload failure.'
  if a.mode=='resume-jpeg-upload':
   assert (B/'input-manifest-original-png.json').exists(),'Transport derivation missing.'
   save(B/'upload-failure-v002.json',previous)
   guard=RT/'submit-after-verified-upload-failure-jpeg.json'
  else:
   save(B/'upload-failure-v001.json',previous)
   guard=RT/'submit-after-verified-upload-failure.json'
 assert not guard.exists(),'Already attempted: inspect recorded task/history; never blind resubmit.'
 args=['task','submit',*params,'--prompt-file',str(B/'prompt.txt')]
 manifest=json.loads((B/'input-manifest.json').read_text(encoding='utf-8'))
 for item in manifest['upload_order']: args+=['--image',str(B/item['path'])]
 save(guard,{'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'argv_without_secrets':args,'policy':'exactly one test; interruption does not cancel upstream task'})
 code,d=run(args,'submit'); task=find_task(d)
 record={'cli_version':'0.2.42','authorization':'用户明确要求本地准备后提交两段；本条mother仅一次；无自动重试','request':params,'quote_credits':q.get('cost_credits'),'task_id':task,'state':d.get('state'),'ok':d.get('ok'),'exit_code':code}
 if isinstance(d.get('error'),dict):record['error']=d['error']
 save(B/'run.json',record);print(json.dumps(record,ensure_ascii=False));raise SystemExit(code)
record=json.loads((B/'run.json').read_text(encoding='utf-8')); task=record.get('task_id');assert task,'No known task ID. Resolve submission ambiguity before further calls.'
out=B/'results'; out.mkdir(exist_ok=True)
if a.mode=='inspect':args=['task','get',task,'--details']
elif a.mode=='get': args=['task','get',task,'--details','--output',str(out)]
else:args=['task','wait',task,'--timeout','55','--poll-interval','8','--output',str(out)]
code,d=run(args,a.mode+'-'+datetime.datetime.now().strftime('%H%M%S'))
save(RT/'latest-task.json',d)
if isinstance(d.get('input'),dict):
 ps=d['input'].get('prompts',[])
 audit={'task_id':task,'observed_state':d.get('state'),'requested_audio':True,'input_audio':d['input'].get('with_audio'),'settings':d.get('settings'),'input_slots':[{'order':i+1,'type':p.get('type'),'name':p.get('name')} for i,p in enumerate(ps)],'cause_of_audio_discrepancy':'unknown; delivered media must be checked'}
 save(B/'server-parameter-check.json',audit)
 for p in ps:
  if p.get('type')=='text':
   content=p.get('content',''); (B/'server-prompt.txt').write_bytes(content.encode('utf-8'));audit['server_prompt_sha256']=hashlib.sha256(content.encode('utf-8')).hexdigest()
 save(B/'server-parameter-check.json',audit)
record['latest_state']=d.get('state') or d.get('error',{}).get('fields',{}).get('state'); record['latest_ok']=d.get('ok')
if d.get('error',{}).get('type')=='timeout_error':record['wait_note']='local wait timeout; upstream continues; do not resubmit'
if 'downloaded_files' in d:record['downloaded_files']=d['downloaded_files']
if d.get('state') in ['failed','canceled']:
 record['terminal_error']={k:d.get(k) for k in ['err_code','err_msg','error'] if k in d}
save(B/'run.json',record)
print(json.dumps({k:d[k] for k in ['ok','task_id','state','type','model','downloaded_files','download_skipped','error','err_code','err_msg'] if k in d},ensure_ascii=False))
raise SystemExit(code)
