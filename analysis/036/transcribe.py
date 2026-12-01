from pathlib import Path
import sys,os,json,subprocess
B=Path(__file__).resolve().parent;C=B.parents[1]/'.tts-cache/case036-asr';C.mkdir(parents=True,exist_ok=True)
for k in ['HF_HOME','TORCH_HOME','TRITON_CACHE_DIR','NUMBA_CACHE_DIR','XDG_CACHE_HOME']:os.environ[k]=str(C)
os.environ.update(PYTHONDONTWRITEBYTECODE='1',HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1');sys.dont_write_bytecode=True;sys.stdout.reconfigure(encoding='utf-8')
import numpy as np,torch
from transformers import WhisperFeatureExtractor,WhisperForConditionalGeneration
from whisper.tokenizer import get_tokenizer
W=Path('C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP');M=W/'ckpts/whisper-large-v3';F=str(W/'ffmpeg_bins/ffmpeg.exe');S='C:/Users/76797/Downloads/stodownload (30).mp4'
feat=WhisperFeatureExtractor.from_pretrained(str(M),local_files_only=True);model=WhisperForConditionalGeneration.from_pretrained(str(M),local_files_only=True,torch_dtype=torch.float16,low_cpu_mem_usage=True,attn_implementation='eager').to('cuda').eval();tok=get_tokenizer(multilingual=True,num_languages=100,language='zh',task='transcribe');rows=[]
chunks=[(0,20),(20,20),(40,21.835)] if len(sys.argv)==1 else [(18,12),(28,12)]
target=B/('transcript-asr.json' if len(sys.argv)==1 else 'transcript-asr-recheck.json')
for start,duration in chunks:
 x=np.frombuffer(subprocess.check_output([F,'-v','error','-ss',str(start),'-i',S,'-t',str(duration),'-f','f32le','-ar','16000','-ac','1','-']),dtype='<f4').copy();ft=feat(x,sampling_rate=16000,return_tensors='pt',return_attention_mask=True)
 with torch.inference_mode():y=model.generate(ft.input_features.to(device='cuda',dtype=torch.float16),attention_mask=ft.attention_mask.to('cuda'),language='zh',task='transcribe',max_new_tokens=350)
 text=tok.decode([n for n in y[0].tolist() if n<50257]);rows.append({'start':start,'end':start+duration,'text':text,'method':'local Whisper-large-v3 ASR; segment-level timing only, not manual transcript'});target.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8');print(start,text,flush=True)
