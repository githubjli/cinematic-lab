from pathlib import Path
import json
import subprocess
import numpy as np
from scipy import signal

here = Path(__file__).resolve().parent
out = here.parent / "outputs/song-analysis-v002"
out.mkdir(parents=True, exist_ok=True)
ff = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe")
song = Path("C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3")
sr, hop, nfft = 16000, 256, 1024
audio = np.frombuffer(subprocess.check_output([str(ff), "-v", "error", "-i", str(song),
    "-f", "f32le", "-ar", str(sr), "-ac", "1", "-"]), dtype="<f4").copy()
_, times, spec = signal.stft(audio, sr, nperseg=nfft, noverlap=nfft-hop, boundary=None)
power = np.abs(spec)
flux = np.maximum(np.diff(power, axis=1), 0).sum(axis=0)
flux = np.r_[0, flux]
flux = (flux - np.percentile(flux, 20)) / max(np.percentile(flux, 95)-np.percentile(flux,20),1e-9)
flux = np.maximum(flux, 0)
peaks, props = signal.find_peaks(flux, distance=int(.18*sr/hop), prominence=.25)
onsets = times[peaks]
strengths = flux[peaks]
env = signal.savgol_filter(flux, 9, 2)
ac = signal.fftconvolve(env-env.mean(), (env-env.mean())[::-1], mode="full")[len(env)-1:]
lags = np.arange(int(sr/hop*60/180), int(sr/hop*60/70))
tempo = 60*sr/hop/lags[np.argmax(ac[lags])]
rows = []
for start in np.arange(0, 126.72, 2):
    mask = (times >= start) & (times < start+2)
    onset_mask = (onsets >= start) & (onsets < start+2)
    rows.append({"start": round(float(start),3), "end": round(float(min(start+2,126.72)),3),
                 "rms": round(float(np.sqrt(np.mean(audio[int(start*sr):int(min(start+2,126.72)*sr)]**2))),5),
                 "onset_count": int(onset_mask.sum()),
                 "max_flux": round(float(flux[mask].max()) if mask.any() else 0,3)})
payload = {"estimated_tempo_bpm": round(float(tempo),2),
           "onsets": [{"time": round(float(t),3), "strength": round(float(s),3)} for t,s in zip(onsets,strengths)],
           "two_second_energy": rows,
           "method": "scipy spectral-flux onset analysis of original song; estimated tempo/downbeats not manually verified"}
(out / "music-features.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
print("tempo", payload["estimated_tempo_bpm"], "onsets", len(onsets), flush=True)
print("strong88-112", [x for x in payload["onsets"] if 88<=x["time"]<=112 and x["strength"]>1.5], flush=True)
