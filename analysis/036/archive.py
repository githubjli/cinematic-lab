from pathlib import Path
import json,datetime
B=Path(__file__).resolve().parent;R=B.parents[1];source=json.loads((B/'source.json').read_text(encoding='utf-8'));O=R/'references/036';O.mkdir(exist_ok=True)
(O/'provenance.json').write_text(json.dumps({'case_id':'036','date':'2026-12-01','source_path':source['path'],'source_sha256':source['sha256'],'source_bytes':int(source['probe']['format']['size']),'duration':float(source['probe']['format']['duration']),'archive_policy':'original retained at user local path; extracted media local/ignored; text analysis committed','analysis':'analysis/036/README.md','method':'knowledge/production-methods/PM-036/method-card.md','prompt_provenance':'visible fragments only; full author Skill and license unavailable','transcription':'Whisper-large-v3 local; first pass 20-40s rejected as hallucination and overlapping short chunks rechecked; not full manual listening'},ensure_ascii=False,indent=2),encoding='utf-8')
print(source['sha256'])
