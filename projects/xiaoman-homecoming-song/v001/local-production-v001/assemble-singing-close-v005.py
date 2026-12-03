"""Replace two song phrases with tested close-up candidates and re-render lyrics."""
from pathlib import Path
import hashlib, json, subprocess

here=Path(__file__).resolve().parent
project=here.parent
ff=Path('C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins')
previous=project/'outputs/full-mv-v003'
lyrics_previous=project/'outputs/full-mv-v004-vertical-lyrics'
out=project/'outputs/full-mv-v005-singing-close'
out.mkdir(parents=True,exist_ok=True)
edl=json.loads((previous/'assembly-manifest.json').read_text(encoding='utf-8'))['edl']
song=Path('C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3')
replacement={10:'CHV14-WOMAN-SING-VILLAGE',23:'CHV15-WOMAN-SING-GREEN'}
concat=[]
for row in edl:
    index=row['index']
    if index in replacement:
        name=replacement[index]
        source=here/'character-runs'/name/('candidate-clean.mp4' if index==10 else 'candidate.mp4')
        assert source.exists(),source
        piece=out/f'{index:02d}-{name}.mp4'
        frames=row['output_frames']
        vf=f'trim=start_frame=0:end_frame={frames},setpts=PTS-STARTPTS,fps=24,scale=1024:576:flags=lanczos,format=yuv420p'
        subprocess.run([str(ff/'ffmpeg.exe'),'-y','-v','error','-i',str(source),'-an','-vf',vf,
                        '-frames:v',str(frames),'-c:v','libx264','-preset','veryfast','-crf','18','-r','24',str(piece)],check=True)
        row['v005_replacement']=str(source)
        row['v005_replacement_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
        row['v005_piece']=str(piece)
    else:
        piece=Path(row['piece'])
    concat.append(f"file '{piece.as_posix()}'")
(out/'concat.txt').write_text('\n'.join(concat)+'\n',encoding='utf-8')
silent=out/'v005-silent.mp4'
subprocess.run([str(ff/'ffmpeg.exe'),'-y','-v','error','-f','concat','-safe','0','-i',str(out/'concat.txt'),
                '-c','copy',str(silent)],check=True)
plain=out/'听见鼓响就回家-MV-近景预审-v005.mp4'
subprocess.run([str(ff/'ffmpeg.exe'),'-y','-v','error','-i',str(silent),'-i',str(song),'-map','0:v:0','-map','1:a:0',
                '-c:v','copy','-c:a','aac','-b:a','256k','-t','126.72',str(plain)],check=True)
ass_text=(lyrics_previous/'lyrics-vertical-v004.ass').read_text(encoding='utf-8-sig')
# ASS uses AABBGGRR; dark plum text plus a fine warm-white edge, no background plate.
ass_text=ass_text.replace('&H00E8F2FA,&H008CCEFF,&HAA15171D,&H80000000',
                           '&H003A2B3A,&H003A2B3A,&H00E8F2FA,&H00000000')
ass_text=ass_text.replace(',1,2.5,1.5,7,',',1,1.0,0.4,7,')
ass_text=ass_text.replace(r'拐\N多\N少\N道\N弯\N，\N也\N回\N家',
    r'{\c&H00F4E7D3&\3c&H003A2B3A&}拐\N多\N少\N道\N弯\N，\N也\N回\N家')
ass=out/'lyrics-vertical-v005.ass'
ass.write_text(ass_text,encoding='utf-8-sig')
final=out/'听见鼓响就回家-MV-近景竖排歌词预审-v005.mp4'
subprocess.run([str(ff/'ffmpeg.exe'),'-y','-v','error','-i',str(plain),'-vf','subtitles=lyrics-vertical-v005.ass',
                '-map','0:v:0','-map','0:a:0','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',
                '-c:a','copy','-movflags','+faststart',str(final)],check=True,cwd=out)
(out/'assembly-manifest.json').write_text(json.dumps({'source_edl':str(previous/'assembly-manifest.json'),
    'source_song':str(song),'replacements':replacement,'edl':edl,'final':str(final),
    'final_sha256':hashlib.sha256(final.read_bytes()).hexdigest(),
    'status':'visual singing close-ups; lip sync unverified'},ensure_ascii=False,indent=2),encoding='utf-8')
print(final)
