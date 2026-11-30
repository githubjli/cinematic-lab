from pathlib import Path
B=Path(__file__).resolve().parent
OLD=B.parents[2]/'tests/vidu-mother-12s-v003'
s=(OLD/'vidu_run.py').read_text(encoding='utf-8').replace("'--duration','12'","'--duration','10'").replace('<=72','<=60').replace('用户先要求12秒方案测试，纠正素材后说不错继续，恢复一次测试','用户要求开始P04，确认六图/环境音方案后说好的继续；仅一条U02含声测试')
(B/'vidu_run.py').write_text(s,encoding='utf-8')
s=(OLD/'review_output.py').read_text(encoding='utf-8').replace("'duration_s':12","'duration_s':10")
(B/'review_output.py').write_text(s,encoding='utf-8')
print('Prepared one-submit guarded Q3 10-second wrapper and review script.')
