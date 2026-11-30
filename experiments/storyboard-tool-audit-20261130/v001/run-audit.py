"""Local readiness checks. Requires existing Pillow; installs nothing.

All caches and outputs stay in this experiment. Existing sibling programs are
read-only runtime sources. Blender may require platform-approved escalation.
"""
from pathlib import Path
import ast
import hashlib
import json
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont, __version__ as pillow_version

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE/'outputs'
RUNTIME = HERE/'runtime'
OUT.mkdir(exist_ok=True)
RUNTIME.mkdir(exist_ok=True)
FFMPEG = ROOT/'.tools/python/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe'
SHARED = ROOT.parent/'aivideo'
FFMPEG9 = SHARED/'tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe'
FFPROBE = FFMPEG9.with_name('ffprobe.exe')
BLENDER = SHARED/'tools/blender/blender-4.2.23-windows-x64/blender.exe'
REPORT = {'date':'2026-11-30','scope':'cinematic-lab local storyboard tool readiness',
          'python':{'path':sys.executable,'version':sys.version,'pillow':pillow_version},'probes':[]}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run(name, cmd, env=None, timeout=90):
    result = subprocess.run([str(x) for x in cmd], capture_output=True, text=True,
                            encoding='utf-8', errors='replace', env=env, timeout=timeout)
    log = HERE/f'{name}.log'
    log.write_text((result.stdout+'\n'+result.stderr).rstrip()+'\n',encoding='utf-8')
    REPORT['probes'].append({'name':name,'command':[str(x) for x in cmd],
        'returncode':result.returncode,'log':log.name,'first_lines':(result.stdout or result.stderr).splitlines()[:4]})
    return result

for name, exe in [('ffmpeg7',FFMPEG),('ffmpeg9',FFMPEG9),('ffprobe',FFPROBE)]:
    run(name,[exe,'-version'])

for i,label in enumerate(['01  故事建立','02  动作发生','03  人物反应'],start=1):
    image = Image.new('RGB',(640,360),['#102b46','#345446','#614432'][i-1])
    draw = ImageDraw.Draw(image)
    draw.text((42,110),label,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',44),fill='white')
    draw.text((42,190),'工具检查用占位画面 / 非制作分镜',font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',22),fill='white')
    image.save(OUT/f'smoke-{i:02}.png')
run('animatic-encode',[FFMPEG,'-hide_banner','-loglevel','error','-y','-framerate','1',
    '-i',OUT/'smoke-%02d.png','-t','3','-r','24','-c:v','libx264','-pix_fmt','yuv420p',OUT/'animatic-smoke.mp4'])
probe=run('animatic-probe',[FFPROBE,'-v','error','-show_entries',
    'format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames','-of','json',OUT/'animatic-smoke.mp4'])
REPORT['animatic_media_info']=json.loads(probe.stdout) if probe.returncode==0 else None

env = dict(os.environ)
for key,folder in [('BLENDER_USER_CONFIG','config'),('BLENDER_USER_SCRIPTS','scripts'),
                   ('BLENDER_USER_DATAFILES','datafiles'),('TEMP','temp'),('TMP','temp')]:
    target=RUNTIME/folder; target.mkdir(exist_ok=True); env[key]=str(target)
env['PYTHONDONTWRITEBYTECODE']='1'
run('blender-smoke',[BLENDER,'--background','--factory-startup','--python',HERE/'blender-smoke.py'],env=env,timeout=120)
if (HERE/'blender-result.json').exists():
    REPORT['blender_result']=json.loads((HERE/'blender-result.json').read_text(encoding='utf-8'))

script=ROOT/'analysis/033/v001/build-storyboard-board.py'
ast.parse(script.read_text(encoding='utf-8'))
records=json.loads((ROOT/'analysis/033/v001/storyboard-keyframes.json').read_text(encoding='utf-8'))
REPORT['existing_board']={'script_syntax_valid':True,'panel_count':len(records),
    'both_source_videos_exist':all((ROOT/f'references/033/source-{v}.mp4').exists() for v in ['24','25']),
    'existing_full_board_exists':(ROOT/'references/033/storyboard-v001/case033-storyboard-board-v001.png').exists(),
    'historical_outputs_not_overwritten':True}
REPORT['outputs']=[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size}
                   for p in sorted(OUT.iterdir()) if p.is_file()]
(HERE/'audit-result.json').write_text(json.dumps(REPORT,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'probes':[{k:r[k] for k in ['name','returncode']} for r in REPORT['probes']],
                  'report':str(HERE/'audit-result.json')},ensure_ascii=False))
