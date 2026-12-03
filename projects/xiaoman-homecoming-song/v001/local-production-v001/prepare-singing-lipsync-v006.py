"""Prepare one actual song-audio-driven InfiniteTalk pilot, without modifying sibling repos."""
from pathlib import Path
import hashlib, json, subprocess

here=Path(__file__).resolve().parent
project=here.parent
root=Path('C:/Users/76797/Desktop/chatgpt/aivideo')
ff=root/'tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe'
song=Path('C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3')
base=json.loads((root/'productions/math/tests/avatar/infinitetalk-mom-test.json').read_text(encoding='utf-8-sig'))
out=project/'outputs/singing-lipsync-v006/pilot-01'
out.mkdir(parents=True,exist_ok=True)
ref=here/'runtime/input/CHV14-WOMAN-SING-VILLAGE-firstframe.png'
audio=out/'song-41.08-44.84-mix.wav'
subprocess.run([str(ff),'-y','-v','error','-ss','41.08','-t','3.76','-i',str(song),
                '-ar','16000','-ac','1','-c:a','pcm_s16le',str(audio)],check=True)
settings=dict(base,prompt='The same young woman in the supplied frame, long dark braid, dusty rose shirt, indigo patterned vest, sings the supplied Chinese song phrase naturally. Her lip movement follows the supplied audio. Cinematic 3D animated feature close-up, stable camera, sunlit village lane, natural wall exposure, no bottom darkening, no other person, no subtitles.',
    negative_prompt='text, letters, subtitle, watermark, black vignette, dark footer, deformed mouth, extra teeth, warped face, different person, background change',
    resolution='640x360',video_length=94,sliding_window_size=94,
    image_refs=[ref.as_posix()],audio_guide=audio.as_posix(),output_filename='homecoming-song-pilot-01',
    keep_intermediate_sliding_windows=0,seed=12020601)
cfg=out/'infinitetalk.json'
cfg.write_text(json.dumps(settings,ensure_ascii=False,indent=2),encoding='utf-8')
(out/'input-manifest.json').write_text(json.dumps({'song':str(song),'song_sha256':hashlib.sha256(song.read_bytes()).hexdigest(),
  'audio':str(audio),'audio_sha256':hashlib.sha256(audio.read_bytes()).hexdigest(),
  'reference':str(ref),'reference_sha256':hashlib.sha256(ref.read_bytes()).hexdigest(),
  'source_time_seconds':[41.08,44.84],'audio_type':'original full mix; no vocal stem',
  'model':'InfiniteTalk 14B INT8 via Wan2GP','fps':25,'frames':94,
  'status':'prepared for audio-driven pilot; no sync result yet'},ensure_ascii=False,indent=2),encoding='utf-8')
print(cfg)
