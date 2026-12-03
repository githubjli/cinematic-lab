"""Prepare three further audio-driven close-up settings, after the first local pilot."""
from pathlib import Path
from PIL import Image
import hashlib,json,subprocess

here=Path(__file__).resolve().parent
project=here.parent
root=Path('C:/Users/76797/Desktop/chatgpt/aivideo')
ff=root/'tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe'
song=Path('C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3')
base=json.loads((root/'productions/math/tests/avatar/infinitetalk-mom-test.json').read_text(encoding='utf-8-sig'))
out_root=project/'outputs/singing-lipsync-v006'
cases=[
 ('ridge-02',10.625,15.25,project/'assets/singing-closeups-v005/KF-WOMAN-RIDGE-C001.png',12020602,
  'The same young Chinese woman with long black braid, dusty rose shirt and indigo vest sings a searching line on the broad loess ridge. Her mouth follows the supplied Chinese singing audio, gaze toward the far village, restrained homesick feeling, gentle wind, stable cinematic close-up. No text, subtitles, vignette, extra person or identity change.'),
 ('green-03',91.333,95.042,here/'runtime/input/CHV15-WOMAN-SING-GREEN-firstframe.png',12020603,
  'The same young Chinese woman with long black braid, dusty rose shirt and indigo vest sings a hopeful returning-home line near the green crops and loess hills. Her mouth follows the supplied Chinese singing audio, subtle expressive eyes, stable cinematic close-up, naturally lit. No text, subtitles, vignette, extra person or identity change.'),
 ('courtyard-04',110.0,114.2,project/'assets/singing-closeups-v005/KF-WOMAN-COURTYARD-C001.png',12020604,
  'The same young Chinese woman with long black braid, dusty rose shirt and indigo vest sings the final tender word home at the open courtyard gate. Her mouth follows the supplied Chinese singing audio and then settles to a relieved smile, natural late sunlight, stable cinematic close-up. No text, subtitles, vignette, extra person or identity change.'),
]
for name,start,end,image_path,seed,prompt in cases:
  out=out_root/name
  out.mkdir(parents=True,exist_ok=True)
  ref=out/'reference.png'
  Image.open(image_path).convert('RGB').resize((1024,576),Image.Resampling.LANCZOS).save(ref)
  audio=out/'song-mix.wav'
  subprocess.run([str(ff),'-y','-v','error','-ss',str(start),'-t',str(end-start),'-i',str(song),
                  '-ar','16000','-ac','1','-c:a','pcm_s16le',str(audio)],check=True)
  frames=round((end-start)*25)
  settings=dict(base,prompt=prompt,negative_prompt='text, letters, subtitle, watermark, black vignette, dark footer, deformed mouth, extra teeth, warped face, different person, background change',
    resolution='640x360',video_length=frames,sliding_window_size=frames,
    image_refs=[ref.as_posix()],audio_guide=audio.as_posix(),output_filename='homecoming-song-'+name,
    keep_intermediate_sliding_windows=0,seed=seed)
  (out/'infinitetalk.json').write_text(json.dumps(settings,ensure_ascii=False,indent=2),encoding='utf-8')
  (out/'input-manifest.json').write_text(json.dumps({'song':str(song),'song_sha256':hashlib.sha256(song.read_bytes()).hexdigest(),
    'source_image':str(image_path),'source_image_sha256':hashlib.sha256(image_path.read_bytes()).hexdigest(),
    'reference':str(ref),'reference_sha256':hashlib.sha256(ref.read_bytes()).hexdigest(),
    'audio':str(audio),'audio_sha256':hashlib.sha256(audio.read_bytes()).hexdigest(),
    'source_time_seconds':[start,end],'audio_type':'original full mix; no vocal stem',
    'fps':25,'frames_requested':frames,'status':'prepared; singing audiovisual review pending'},ensure_ascii=False,indent=2),encoding='utf-8')
  print(name,frames,out/'infinitetalk.json')
