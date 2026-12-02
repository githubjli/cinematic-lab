from pathlib import Path
import hashlib
import json
import shutil

here = Path(__file__).resolve().parent
project = here.parent
source_wf = Path("C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/comma-spring-field/v001/local-production-v001/workflows/SP02-I2V.api.json")
shots = [
    ("landscape", "LSV09-RIDGE-STYLIZED", "BG03-RIDGE-STYLIZED-C001.png", 12020209,
     "One continuous cinema-grade stylized 3D animated-film landscape shot, no cuts. Preserve the reference first frame's single winding road, village position, broad sculpted loess hills, warm left-side sunlight and layered atmospheric depth. The camera glides gently forward along the existing road at low height. Keep the hills as calm large landform masses with only a few broad erosion lines; do not create dense crack-like microtextures, new terracing, tiny repeating grasses or stones. A few foreground grasses sway subtly but remain attached. Distant land and village remain geometrically stable. No person, text, collage or scene change; quiet wind only."),
    ("character", "CHV08-DRUM-TWO-SHOT", "CHV04-DRUM-TWO-SHOT-C001.png", 12020210,
     "One continuous cinema-grade stylized 3D animated-film medium two-shot, no cuts. Preserve exactly the TWO clearly visible foreground drummers from the first frame: tall young man on picture right in a white head towel and cream shirt; lean gray-bearded older man on picture left in dark cap and indigo shirt. Their faces, ages, clothing, drum straps and one red waist drum each remain recognizable. Each keeps one wooden stick in each hand. They take one small grounded step and tap their own drum once with modest arm motion, then exchange a brief proud glance. The camera makes a small stable side-follow; focus stays on both faces, background crowd remains soft and distant. No new foreground person, no duplicated hands, sticks or drums, no lip-synced singing or scene change; very soft local drum ambience only."),
]
for kind, name, image, seed, prompt in shots:
    src = project / "assets/style-rebuild-v002" / image
    dest = here / "runtime/input" / f"{name}-firstframe.png"
    shutil.copy2(src, dest)
    wf = json.loads(source_wf.read_text(encoding="utf-8"))
    wf["1"]["inputs"]["image"] = dest.name
    wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
    wf["15"]["inputs"]["noise_seed"] = seed
    wf["23"]["inputs"]["filename_prefix"] = f"homecoming/style-v002/{name}-C001"
    folder = here / f"{kind}-workflows"
    (folder / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
    (folder / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
    (folder / f"{name}.input.json").write_text(json.dumps({
        "source": str(src), "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
        "runtime_input": str(dest), "runtime_input_sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
        "source_workflow": str(source_wf), "source_workflow_sha256": hashlib.sha256(source_wf.read_bytes()).hexdigest(),
        "model": "MiniMax H3 FL2VA pruned int8", "width": 1024, "height": 576,
        "frames": 124, "fps": 24, "steps": 20, "seed": seed,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(name, "prepared", flush=True)
