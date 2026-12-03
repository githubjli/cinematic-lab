"""Absolute-time song-cue edit. Never stretch or replace the original music."""
from pathlib import Path
import hashlib
import json
import subprocess

here = Path(__file__).resolve().parent
project = here.parent
ff = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins")
song = Path("C:/Users/76797/xwechat_files/wxid_cysdkfqyayi421_83fd/msg/file/2026-12/听见鼓响就回家 (1).mp3")
out = project / "outputs/full-mv-v003"
pieces = out / "pieces"
pieces.mkdir(parents=True, exist_ok=True)

# Boundaries were chosen from lyric events and nearby onset candidates, then snapped to 24fps.
# They are editorial candidates, not proven musical downbeats.
cuts = [0,5.304,10.608,15.248,20.688,24.368,29.936,33.664,37.376,41.104,
        44.832,50.4,54.128,57.84,61.568,65.312,70.4,72.272,75.984,79.712,
        83.904,87.616,91.344,95.056,98.768,104.368,109.936,113.664,120.176,126.72]
shots = [
    ("landscape","LS01-RIVER","黄河开篇",124),
    ("landscape","LSB01-RIVER","黄河续镜",124),
    ("landscape","LSV09-RIDGE-STYLIZED","梁上道路",124),
    ("character","CHV01-RETURN-RIDGE","归人初见",124),
    ("landscape","LSB02-RIDGE","远方村庄",124),
    ("landscape","LS04-GREEN","归路过门",124),
    ("landscape","LS07-SQUARE","远鼓声前空场",124),
    ("landscape","LS06-LANE","黄土起风",124),
    ("character","CHV03-RETURN-LANE","红绸露墙与反应",124),
    ("landscape","LSB06-LANE","村巷纵深",124),
    ("character","CHV02-RETURN-GREEN","脚步慢的抒情回望",124),
    ("character","CHV04-DRUM-TROUPE","鼓队入画",80),
    ("character","CHV10-BIG-DRUM-SINGLE","一槌大鼓",90),
    ("character","CHV08-DRUM-TWO-SHOT","二槌双人呼应",124),
    ("character","CHV11-ELDER-RED-CLOTH","红绸过长者肩",124),
    ("character","CHV12-ELDER-MUD-SHOES","布鞋泥点",124),
    ("landscape","LS05-HARVEST","过门",124),
    ("character","CHV09-DRUM-LOW-LUNGE","器乐间奏腰鼓动作",124),
    ("harvest","HV01-WIDE","丰收群像",124),
    ("harvest","HV02-MEDIUM","丰收青年",124),
    ("landscape","LSC02-GREEN-SHADE","谁在等的空路",124),
    ("landscape","LSC01-RIVER-LOW","黄河再现",72),
    ("character","CHV06-RETURN-GREEN-CONT","归人走近",124),
    ("landscape","LSB07-SQUARE","回家前广场",124),
    ("character","CHV05-HANDOFF","递槌",124),
    ("character","CHV13-WOMAN-DRUM-REPLY","一敲一应",124),
    ("character","CHV07-HANDOFF-CONT","二人余韵",124),
    ("landscape","LS08-THRESHOLD","院门",124),
    ("landscape","LSB08-THRESHOLD","回家尾镜",124),
]
assert len(cuts) == len(shots)+1
frame_cuts = [round(t*24) for t in cuts]
assert frame_cuts[0] == 0 and frame_cuts[-1] == 3041
assert all(b>a for a,b in zip(frame_cuts,frame_cuts[1:]))

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

manifest, concat = [], []
for i, (kind,name,role,cap) in enumerate(shots):
    src = here / f"{kind}-runs" / name / "candidate.mp4"
    assert src.exists(), src
    target_frames = frame_cuts[i+1]-frame_cuts[i]
    source_frames = min(cap, target_frames, 124)
    piece = pieces / f"{i+1:02d}-{name}.mp4"
    vf = (f"trim=start_frame=0:end_frame={source_frames},"
          f"setpts=(PTS-STARTPTS)*{target_frames/source_frames:.9f},fps=24,"
          "tpad=stop_mode=clone:stop_duration=0.5,scale=1024:576:flags=lanczos,format=yuv420p")
    subprocess.run([str(ff/"ffmpeg.exe"),"-y","-v","error","-i",str(src),"-an",
        "-vf",vf,"-frames:v",str(target_frames),"-c:v","libx264","-preset","veryfast",
        "-crf","18","-r","24",str(piece)],check=True)
    concat.append(f"file '{piece.as_posix()}'")
    manifest.append({"index":i+1,"role":role,"shot":name,"kind":kind,
        "start_seconds":frame_cuts[i]/24,"end_seconds":frame_cuts[i+1]/24,
        "source":str(src),"source_sha256":sha(src),"source_frames":source_frames,
        "output_frames":target_frames,"piece":str(piece),"piece_sha256":sha(piece)})
    print(i+1,name,f"{frame_cuts[i]/24:.3f}-{frame_cuts[i+1]/24:.3f}",flush=True)

list_file=out/"concat.txt"
list_file.write_text("\n".join(concat)+"\n",encoding="utf-8")
silent=out/"full-mv-v003-silent.mp4"
subprocess.run([str(ff/"ffmpeg.exe"),"-y","-v","error","-f","concat","-safe","0",
                "-i",str(list_file),"-c","copy",str(silent)],check=True)
final=out/"听见鼓响就回家-MV-声画重剪预审-v003.mp4"
subprocess.run([str(ff/"ffmpeg.exe"),"-y","-v","error","-i",str(silent),"-i",str(song),
                "-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","256k",
                "-t","126.72","-movflags","+faststart",str(final)],check=True)
(out/"assembly-manifest.json").write_text(json.dumps({"source_song":str(song),
    "source_song_sha256":sha(song),"video":str(final),"video_sha256":sha(final),
    "duration_seconds":126.72,"fps":24,"video_frames":3041,"edl":manifest,
    "status":"song-cue edit candidate; full director listening review pending"},
    ensure_ascii=False,indent=2),encoding="utf-8")
print(final,flush=True)
