from pathlib import Path
import json
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
OUT = PROJECT / "outputs/song-analysis-v001"
OUT.mkdir(parents=True, exist_ok=True)
CACHE = PROJECT / ".tts-cache/song-analysis"
CACHE.mkdir(parents=True, exist_ok=True)
for key in ("HF_HOME", "TORCH_HOME", "TRITON_CACHE_DIR", "NUMBA_CACHE_DIR", "XDG_CACHE_HOME"):
    os.environ[key] = str(CACHE)
os.environ.update(PYTHONDONTWRITEBYTECODE="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
import torch
from transformers import WhisperFeatureExtractor, WhisperForConditionalGeneration
from whisper.tokenizer import get_tokenizer

W = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP")
F = str(W / "ffmpeg_bins/ffmpeg.exe")
M = W / "ckpts/whisper-large-v3"
SONG = Path("C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3")
feature = WhisperFeatureExtractor.from_pretrained(str(M), local_files_only=True)
model = WhisperForConditionalGeneration.from_pretrained(
    str(M), local_files_only=True, torch_dtype=torch.float16,
    low_cpu_mem_usage=True, attn_implementation="eager"
).to("cuda").eval()
tokenizer = get_tokenizer(multilingual=True, num_languages=100, language="zh", task="transcribe")
rows = []
for start in (0, 18, 36, 54, 72, 90, 108):
    duration = min(22, 126.72 - start)
    audio = np.frombuffer(subprocess.check_output([
        F, "-v", "error", "-ss", str(start), "-i", str(SONG),
        "-t", str(duration), "-f", "f32le", "-ar", "16000", "-ac", "1", "-"
    ]), dtype="<f4").copy()
    feat = feature(audio, sampling_rate=16000, return_tensors="pt", return_attention_mask=True)
    with torch.inference_mode():
        result = model.generate(
            feat.input_features.to(device="cuda", dtype=torch.float16),
            attention_mask=feat.attention_mask.to("cuda"),
            language="zh", task="transcribe", max_new_tokens=180
        )
    text = tokenizer.decode([token for token in result[0].tolist() if token < 50257])
    rows.append({"start": start, "end": start + duration, "asr": text,
                 "method": "local Whisper large-v3; segment-level rough ASR of song, not verified lyric timing"})
    (OUT / "asr-segments.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print(start, text, flush=True)
