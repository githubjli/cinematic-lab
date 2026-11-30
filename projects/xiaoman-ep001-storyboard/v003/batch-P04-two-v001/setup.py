from pathlib import Path
import json
B=Path(__file__).resolve().parent
SOURCE=B.parents[1]/'v002/tests/vidu-mother-12s-v003'
for name,duration,limit in [('mother',10,60),('cat',12,72)]:
 d=B/name;d.mkdir(exist_ok=True)
 s=(SOURCE/'vidu_run.py').read_text(encoding='utf-8').replace("'--duration','12'",f"'--duration','{duration}'").replace('<=72',f'<={limit}').replace('用户先要求12秒方案测试，纠正素材后说不错继续，恢复一次测试',f'用户明确要求本地准备后提交两段；本条{name}仅一次；无自动重试')
 (d/'vidu_run.py').write_text(s,encoding='utf-8')
 s=(SOURCE/'review_output.py').read_text(encoding='utf-8').replace("'duration_s':12",f"'duration_s':{duration}")
 (d/'review_output.py').write_text(s,encoding='utf-8')
(B/'.gitignore').write_text('**/runtime/\n**/results/\n**/__pycache__/\n',encoding='utf-8')
print('Created two independently guarded one-submit runners.')
