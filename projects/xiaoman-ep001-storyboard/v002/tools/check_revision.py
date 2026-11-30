from pathlib import Path
import json,hashlib
BASE=Path(__file__).resolve().parents[1]
shots=json.loads((BASE/'source/shot-contracts-v002.json').read_text(encoding='utf-8'))
assert len(shots)==38
assert len({s['id'] for s in shots})==38
assert sum(s['planned_seconds'] for s in shots)==176
assert shots[0]['start_seconds']==0 and shots[-1]['end_seconds']==176
assert all(a['end_seconds']==b['start_seconds'] for a,b in zip(shots,shots[1:]))
assert all(s['image'] is None for s in shots) # images must be explicitly adopted separately
audio='\n'.join(s['audio'] for s in shots)
required=['你也看上了','明早九点','我到了','会改衣服','先来试','找到地方了','订好了','明早有活','人家写的干什么','衣服上的活','那人又来了','来收剩下的布','这还没动过呢','先搬下来','这价也卖','怎么没声了','那匹没动过的','留着干什么','等我做成衣服','先把你自己安顿好','知道了','屋里漏水','我到门口了','真对不住']
assert all(x in audio for x in required),[x for x in required if x not in audio]
ids=[s['id'] for s in shots]
assert [ids.index('EP001_SH'+k) for k in ['100A','100B','105','110A','110B','115']]==sorted(ids.index('EP001_SH'+k) for k in ['100A','100B','105','110A','110B','115'])
prompt=json.loads((BASE/'source/generation-prompt-mother-v001.json').read_text(encoding='utf-8'))
record={'scope':'structural and dialogue presence only; visual/motion/audio approval not implied','shot_count':38,'planned_seconds':176,'timeline_contiguous':True,'source_dialogue_presence':required,'images_adopted':0,'generation_mode':'built-in image_gen','generation_inputs':[{'order':i+1,'path':p,'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest()} for i,p in enumerate(prompt['refs'])],'prompt_sha256':hashlib.sha256(prompt['prompt'].encode('utf-8')).hexdigest(),'model_internal_version':'unknown','seed':'unknown','cost':'unknown'}
(BASE/'source/structural-check-v001.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
print('PASS: 38 shots / 176s / contiguous timeline / dialogue present / unadopted images explicit')
