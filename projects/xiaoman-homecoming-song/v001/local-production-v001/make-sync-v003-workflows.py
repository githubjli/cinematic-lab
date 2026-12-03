from pathlib import Path
import hashlib
import json
import shutil
import subprocess

here = Path(__file__).resolve().parent
project = here.parent
base = here / "character-workflows/CHV08-DRUM-TWO-SHOT.api.json"
ff = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe")
source = json.loads(base.read_text(encoding="utf-8"))
shots = [
    ("CHV11-ELDER-RED-CLOTH", project / "assets/music-sync-v003/KF-ELDER-RED-CLOTH-C001.png", 12020311,
     "One continuous cinematic stylized 3D animated-film shot, no cuts. Exactly ONE lean older gray-bearded village drummer in a dark cap and indigo work shirt walks two grounded steps toward the open courtyard gate. Preserve his exact face, clothes, one waist drum and old cloth shoes. The single red silk strip remains attached to the wall at picture left and drapes over his shoulder; a light wind lifts its free end once while it stays connected. He turns his head slightly toward an offscreen familiar call, restrained warm recognition. Stable eye-level gentle side-follow camera, consistent courtyard, stone wall and late sun. No younger woman, new people, extra ribbon, extra drum or scene change; no speech or music."),
    ("CHV12-ELDER-MUD-SHOES", project / "assets/music-sync-v003/KF-ELDER-MUD-SHOES-C001.png", 12020312,
     "One continuous cinematic animated-film insert shot, no cuts. Preserve only the SAME older man's two worn brown cloth shoes, charcoal trouser hems and dusty loess courtyard ground from the first frame. The planted shoe stays fixed as the lifted shoe moves forward a modest distance and lands heel then sole, transferring body weight naturally; a few tiny dust grains move at contact. Keep the low ground-level camera stable with a subtle follow, soft late sun and blurred stone wall. Exactly two legs and two shoes, no floating sole, foot sliding, new person, scene change, speech or music."),
    ("CHV13-WOMAN-DRUM-REPLY", here / "character-runs/CHV07-HANDOFF-CONT/candidate.mp4", 12020313,
     "One continuous cinematic stylized 3D animated-film medium two-shot, no cuts. Continue the exact final frame: the young woman at picture right in red shirt and indigo vest already holds ONE short wooden drumstick; the gray-bearded older man at picture left wears ONE small red waist drum. She gently brings the same stick down in a short controlled arc and taps the center of his visible drumhead ONCE, then lifts the stick clear. The older man responds with a small open-palm tap on his own drumhead, then they exchange a quiet smile. Keep the two faces, one drum, one stick, hands and straps stable; neither body changes position. Both contacts must be visible and separate in time. No extra person, drum, stick, hand, scene change, speech or music."),
]
for kind, source_path, seed, prompt in shots:
    dest = here / "runtime/input" / f"{kind}-firstframe.png"
    if source_path.suffix == ".mp4":
        subprocess.run([str(ff), "-y", "-v", "error", "-sseof", "-0.08", "-i", str(source_path),
                        "-frames:v", "1", str(dest)], check=True)
    else:
        shutil.copy2(source_path, dest)
    wf = json.loads(base.read_text(encoding="utf-8"))
    wf["1"]["inputs"]["image"] = dest.name
    wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
    wf["15"]["inputs"]["noise_seed"] = seed
    wf["23"]["inputs"]["filename_prefix"] = f"homecoming/sync-v003/{kind}-C001"
    folder = here / "character-workflows"
    (folder / f"{kind}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
    (folder / f"{kind}.prompt.txt").write_text(prompt, encoding="utf-8")
    (folder / f"{kind}.input.json").write_text(json.dumps({
        "source": str(source_path), "source_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
        "runtime_input": str(dest), "runtime_input_sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
        "model": "MiniMax H3 FL2VA pruned int8", "width": 1024, "height": 576,
        "frames": 124, "fps": 24, "steps": 20, "seed": seed,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(kind, "prepared", flush=True)
