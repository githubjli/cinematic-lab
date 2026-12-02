from pathlib import Path
import hashlib
import json
import shutil

here = Path(__file__).resolve().parent
project = here.parent
src_wf = Path("C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/comma-spring-field/v001/local-production-v001/workflows/SP02-I2V.api.json")
inputs = here / "runtime/input"
workflows = here / "landscape-workflows"
shots = [
    ("LSC01-RIVER-LOW", "BG01-YELLOW-RIVER-C001.png",
     "One continuous cinematic 3D animated-feature landscape shot, no cuts. Preserve the exact river bend and loess ridges in the first frame. Calm clear late-afternoon weather. The camera glides gently lower toward the near riverbank as coherent small water ripples catch golden light. The hills, shoreline and horizon remain fixed and believable. No people, boats, new buildings, flying objects or dissolving landforms. No speech or music."),
    ("LSC02-GREEN-SHADE", "BG07-GREEN-CROPS-TREES-C001.png",
     "One continuous cinematic 3D animated-feature landscape shot, no cuts. Preserve the exact planted green crop rows, existing tree canopy, pathway and distant loess hills in the first frame. The camera makes a slow low forward dolly under the existing tree, through dappled sun and the quiet path. Crop leaves remain attached to their stalks and move only very slightly; no objects fly through the air. No people, animals, new plants, scene change, speech or music."),
]
for i, (name, filename, prompt) in enumerate(shots, 1):
    src = project / "assets/chatgpt-v001" / filename
    inp = inputs / f"{name}-firstframe.png"
    shutil.copy2(src, inp)
    wf = json.loads(src_wf.read_text(encoding="utf-8"))
    wf["1"]["inputs"]["image"] = inp.name
    wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
    wf["15"]["inputs"]["noise_seed"] = 12021200 + i
    wf["23"]["inputs"]["filename_prefix"] = f"homecoming/landscapes/{name}-C001"
    (workflows / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
    (workflows / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
    (workflows / f"{name}.input.json").write_text(json.dumps({
        "source": str(src), "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
        "runtime_input": str(inp), "first_frame_sha256": hashlib.sha256(inp.read_bytes()).hexdigest(),
        "source_workflow": str(src_wf), "model": "MiniMax H3 FL2VA pruned int8",
        "width": 1024, "height": 576, "frames": 124, "fps": 24, "steps": 20,
        "seed": 12021200 + i,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(name, "prepared", flush=True)
