"""Burn editable, line-timed vertical lyrics onto the v003 preview."""
from pathlib import Path
import hashlib
import json
import subprocess

project = Path(__file__).resolve().parent.parent
source = project / "outputs/full-mv-v003/听见鼓响就回家-MV-声画重剪预审-v003.mp4"
output_dir = project / "outputs/full-mv-v004-vertical-lyrics"
output_dir.mkdir(parents=True, exist_ok=True)
ff = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins")

# Text corrected from the source MP3's embedded lyrics. Times are editorial
# estimates from the local ASR candidates and song-cue EDL, pending listening review.
cues = [
    (0.30, 10.40, "黄河拐弯哎，弯套弯"),
    (10.55, 22.80, "谁在那梁上，喊我乳名名"),
    (33.70, 37.20, "黄土坡上风一扬"),
    (37.40, 41.00, "一头红绸露出墙"),
    (41.10, 45.00, "小时候嫌那山路长"),
    (45.10, 49.90, "今儿嫌我脚步慢"),
    (54.00, 57.65, "一槌敲得黄土颤"),
    (57.78, 61.35, "二槌催我上山梁"),
    (61.48, 65.15, "红绸绸翻过爹的肩"),
    (65.28, 69.90, "那双布鞋还沾着泥点点"),
    (84.00, 87.55, "谁在那梁上等我呀"),
    (87.62, 91.20, "黄河拐过几道弯"),
    (91.30, 98.50, "拐多少道弯，也回家"),
    (98.75, 104.20, "爹把那鼓槌递给我"),
    (104.35, 107.05, "我敲一声"),
    (107.12, 109.80, "他应一声"),
    (110.05, 119.85, "哎，回家"),
]

def stamp(t):
    h = int(t // 3600)
    m = int(t // 60) % 60
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def vertical(text):
    # Avoid an excessively tall punctuation cell at phrase endings.
    return r"\N".join(text)

header = """[Script Info]
Title: 听见鼓响就回家 - 左侧竖排歌词 v004
ScriptType: v4.00+
PlayResX: 1024
PlayResY: 576
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Vertical,Noto Serif CJK SC,30,&H00E8F2FA,&H008CCEFF,&HAA15171D,&H80000000,1,0,0,0,100,100,0,0,1,2.5,1.5,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
lines = []
for start, end, lyric in cues:
    assert 0 <= start < end <= 126.72
    assert len(lyric) <= 14, lyric
    # Rise by 5 pixels on entry and settle at a steady left-edge position.
    style = r"{\an7\pos(51,57)\fad(190,220)\t(0,220,\fscx106\fscy106)\t(220,480,\fscx100\fscy100)}"
    lines.append(f"Dialogue: 0,{stamp(start)},{stamp(end)},Vertical,,0,0,0,,{style}{vertical(lyric)}")

ass = output_dir / "lyrics-vertical-v004.ass"
ass.write_text(header + "\n".join(lines) + "\n", encoding="utf-8-sig")
target = output_dir / "听见鼓响就回家-MV-左侧竖排歌词预审-v004.mp4"
subprocess.run([str(ff / "ffmpeg.exe"), "-y", "-v", "error", "-i", str(source),
                "-vf", "subtitles=lyrics-vertical-v004.ass",
                "-map", "0:v:0", "-map", "0:a:0", "-c:v", "libx264", "-preset", "medium",
                "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart",
                str(target)], check=True, cwd=output_dir)
manifest = {"source": str(source), "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "output": str(target), "output_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
            "subtitle": str(ass), "cues": [{"start": a, "end": b, "text": c} for a,b,c in cues],
            "timing_status": "editorial estimate; full listening and user review pending"}
(output_dir / "lyric-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(target)
