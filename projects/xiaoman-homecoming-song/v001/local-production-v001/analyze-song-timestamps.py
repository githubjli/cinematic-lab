from pathlib import Path
import json
import os
import subprocess
import sys

here = Path(__file__).resolve().parent
project = here.parent
out = project / "outputs/song-analysis-v002"
out.mkdir(parents=True, exist_ok=True)
cache = project / ".tts-cache/song-analysis"
cache.mkdir(parents=True, exist_ok=True)
for key in ("HF_HOME", "TORCH_HOME", "TRITON_CACHE_DIR", "NUMBA_CACHE_DIR", "XDG_CACHE_HOME"):
    os.environ[key] = str(cache)
os.environ.update(PYTHONDONTWRITEBYTECODE="1", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
import torch
from transformers import WhisperFeatureExtractor, WhisperForConditionalGeneration
from whisper.tokenizer import get_tokenizer

root = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP")
model_path = root / "ckpts/whisper-large-v3"
song = Path("C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3")
ff = str(root / "ffmpeg_bins/ffmpeg.exe")
feature = WhisperFeatureExtractor.from_pretrained(str(model_path), local_files_only=True)
tokenizer = get_tokenizer(multilingual=True, num_languages=100, language="zh", task="transcribe")
model = WhisperForConditionalGeneration.from_pretrained(
    str(model_path), local_files_only=True, torch_dtype=torch.float16,
    low_cpu_mem_usage=True, attn_implementation="eager"
).to("cuda").eval()
rows = []
for start in (0, 12, 24, 36, 48, 60, 72, 84, 96, 108):
    duration = min(18, 126.72-start)
    audio = np.frombuffer(subprocess.check_output([ff, "-v", "error", "-ss", str(start),
        "-i", str(song), "-t", str(duration), "-f", "f32le", "-ar", "16000", "-ac", "1", "-"]),
        dtype="<f4").copy()
    feat = feature(audio, sampling_rate=16000, return_tensors="pt", return_attention_mask=True)
    with torch.inference_mode():
        result = model.generate(feat.input_features.to(device="cuda", dtype=torch.float16),
            attention_mask=feat.attention_mask.to("cuda"), language="zh", task="transcribe",
            return_timestamps=True, max_new_tokens=220)
    tokens = result[0].tolist()
    decoded = tokenizer.decode_with_timestamps(tokens)
    rows.append({"chunk_start": start, "chunk_duration": duration, "raw_timestamped_asr": decoded,
                 "token_ids": tokens, "method": "local Whisper large-v3 timestamp tokens; sung lyrics may misrecognize"})
    (out / "asr-timestamps.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print(start, decoded, flush=True)
