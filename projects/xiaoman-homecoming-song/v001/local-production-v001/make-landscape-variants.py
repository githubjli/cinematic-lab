from pathlib import Path
import hashlib
import json
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
INPUT = HERE / "runtime/input"
WF = HERE / "landscape-workflows"
SOURCE = Path("C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/comma-spring-field/v001/local-production-v001/workflows/SP02-I2V.api.json")
FF = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe")
SHOTS = [
    ("LS01-RIVER", "Continue the same broad river panorama from the supplied first frame. The camera gently rises and tracks right above the existing slope while river reflections move subtly. Landforms and horizon remain coherent, no new water channel, buildings or people."),
    ("LS02-RIDGE", "Continue along the same ridge road. A slow grounded forward move reveals a little more of the already visible village ahead; sparse grasses sway. The single road must keep the same route and hillside, no cliff collapse or new path."),
    ("LS03-FIELD", "A restrained low forward camera glide along the fixed path between existing sorghum and corn. Only nearest leaves and seed heads sway softly in a mild breeze; absolutely no birds, flying stalks, airborne grain, debris or storm. Keep standing crop rows, sheaves and distant village unchanged."),
    ("LS04-GREEN", "Continue slowly forward under the same green-leaved trees, camera drifting right along the visible path. Sun rays and natural leaf shadows slide lightly across ground, plants remain rooted, distant ridge fixed. No new vegetation, animals or people."),
    ("LS05-HARVEST", "Continue a calm lateral dolly beside the same stacked corn cobs and tied red sorghum. Woven mat, crops and stone wall stay physically fixed; dappled leaf shadows change with breeze. No loose crops fly and no object multiplies."),
    ("LS06-LANE", "Continue the same eye-level track toward the open square, moving past the red cloth's fixed stone wall corner. Cloth flutters but stays attached, houses and path remain consistent; no spontaneous people or instruments."),
    ("LS07-SQUARE", "Continue a very slow low lateral camera glide across the empty square, revealing the existing road beyond. Sunlit ground texture and tree shadows remain coherent; no new crowd, drums, buildings or signs."),
    ("LS08-THRESHOLD", "Continue the same gentle camera push through the open courtyard gate toward the center of the empty yard. Stable fixed wooden doors, wall, bench and jar; warm tree-leaf shadow play only, no added person or object."),
]
for index, (original, action) in enumerate(SHOTS, 1):
    name = original.replace("LS", "LSB", 1)
    src_video = HERE / "landscape-runs" / original / "candidate.mp4"
    first = INPUT / f"{name}-firstframe.png"
    first.parent.mkdir(parents=True, exist_ok=True)
    if original == "LS03-FIELD":
        source = PROJECT / "assets/chatgpt-v001/BG06-SORGHUM-CORN-FIELD-C001.png"
        shutil.copy2(source, first)
        source_type = "original scene master; previous clip had hallucinated flying debris"
        source_path = str(source)
    else:
        subprocess.run([str(FF), "-y", "-v", "error", "-sseof", "-0.08", "-i", str(src_video), "-frames:v", "1", str(first)], check=True)
        source_type = "prior clip near-end frame continuation"
        source_path = str(src_video)
    prompt = "One continuous cinematic 3D animated-feature shot, no cuts. Preserve the supplied first frame's exact terrain, architecture, objects and sunlight. " + action + " No scene change, dissolve, collage, speech or music; natural wind or local ambience only."
    wf = json.loads(SOURCE.read_text(encoding="utf-8"))
    wf["1"]["inputs"]["image"] = first.name
    wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
    wf["15"]["inputs"]["noise_seed"] = 12021100 + index
    wf["23"]["inputs"]["filename_prefix"] = f"homecoming/landscapes/{name}-C001"
    (WF / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
    (WF / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
    (WF / f"{name}.input.json").write_text(json.dumps({
        "source": source_path, "source_type": source_type,
        "source_sha256": hashlib.sha256(Path(source_path).read_bytes()).hexdigest(),
        "actual_first_frame": str(first), "first_frame_sha256": hashlib.sha256(first.read_bytes()).hexdigest(),
        "model": "MiniMax H3 FL2VA pruned int8", "width": 1024, "height": 576,
        "frames": 124, "fps": 24, "steps": 20, "seed": 12021100 + index,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(name, "prepared", flush=True)
