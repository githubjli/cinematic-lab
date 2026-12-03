"""Assemble four song-audio-driven close-ups without changing the original master audio."""
from pathlib import Path
import hashlib,json,subprocess

here=Path(__file__).resolve().parent
project=here.parent
ff=Path('C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins')
v003=project/'outputs/full-mv-v003'
v005=project/'outputs/full-mv-v005-singing-close'
out=project/'outputs/full-mv-v006-audio-singing'
out.mkdir(parents=True,exist_ok=True)
song=Path('C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3')
edl=json.loads((v003/'assembly-manifest.json').read_text(encoding='utf-8'))['edl']
close={3:'ridge-02',10:'pilot-01',23:'green-03',27:'courtyard-04'}
concat=[]
for row in edl:
    ix=row['index']
    if ix in close:
        name=close[ix]
        file_name='homecoming-song-pilot-01.mp4' if name=='pilot-01' else f'homecoming-song-{name}.mp4'
        source=project/'outputs/singing-lipsync-v006'/name/file_name
        assert source.exists(),source
        piece=out/f'{ix:02d}-{name}.mp4'
        frames=row['output_frames']
        # Time-preserving frame sampling, never change music tempo.
        vf=f'fps=24,scale=1024:576:flags=lanczos,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.2'
        subprocess.run([str(ff/'ffmpeg.exe'),'-y','-v','error','-i',str(source),'-an','-vf',vf,
            '-frames:v',str(frames),'-c:v','libx264','-preset','veryfast','-crf','18','-r','24',str(piece)],check=True)
        row['v006_replacement']=str(source)
        row['v006_replacement_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
        row['v006_piece']=str(piece)
    else:
        piece=Path(row['piece'])
    concat.append(f"file '{piece.as_posix()}'")
(out/'concat.txt').write_text('\n'.join(concat)+'\n',encoding='utf-8')
silent=out/'v006-silent.mp4'
subprocess.run([str(ff/'ffmpeg.exe'),'-y','-v','error','-f','concat','-safe','0','-i',str(out/'concat.txt'),
                '-c','copy',str(silent)],check=True)
plain=out/'听见鼓响就回家-MV-四场景原唱驱动预审-v006-无字.mp4'
subprocess.run([str(ff/'ffmpeg.exe'),'-y','-v','error','-i',str(silent),'-i',str(song),
    '-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-t','126.72',str(plain)],check=True)
ass=(v005/'lyrics-vertical-v005.ass').read_text(encoding='utf-8-sig')
(out/'lyrics-vertical-v006.ass').write_text(ass,encoding='utf-8-sig')
final=out/'听见鼓响就回家-MV-四场景原唱驱动竖排歌词预审-v006.mp4'
subprocess.run([str(ff/'ffmpeg.exe'),'-y','-v','error','-i',str(plain),'-vf','subtitles=lyrics-vertical-v006.ass',
    '-map','0:v:0','-map','0:a:0','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',
    '-c:a','copy','-movflags','+faststart',str(final)],check=True,cwd=out)
(out/'assembly-manifest.json').write_text(json.dumps({'base_edl':str(v003/'assembly-manifest.json'),
  'source_song':str(song),'source_song_sha256':hashlib.sha256(song.read_bytes()).hexdigest(),
  'replacements':close,'edl':edl,'output':str(final),'output_sha256':hashlib.sha256(final.read_bytes()).hexdigest(),
  'status':'audio-driven generation complete; exact phoneme and singer-identity review pending'},
  ensure_ascii=False,indent=2),encoding='utf-8')
print(final)
