from pathlib import Path
import hashlib
import json
import shutil

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
RUNTIME = HERE / "runtime"
INPUT = RUNTIME / "input"
WF = HERE / "harvest-workflows"
SOURCE = Path("C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/comma-spring-field/v001/local-production-v001/workflows/SP02-I2V.api.json")
INPUT.mkdir(parents=True, exist_ok=True)
WF.mkdir(parents=True, exist_ok=True)

SHOTS = {
    "HV01-WIDE": {
        "source": PROJECT / "assets/chatgpt-v001/KF-HARVEST-WIDE-C001.png",
        "seed": 12020801,
        "prompt": (
            "One continuous 5-second cinematic 3D animated-film shot, no cuts. Preserve the supplied first frame's exact six adult villagers, clothing, faces, harvest yard, tree, sunlight, wooden winnowing shovel and wheat pile; do not add, remove or duplicate anyone. The young man at center makes one SMALL controlled upward winnowing motion with the wooden shovel. Golden threshed WHEAT kernels arc upward, then fall under gravity onto the same ground pile, while much lighter thin chaff drifts to picture right with the breeze. Nearby workers have only subtle natural smiles, basket handling and body weight shifts; nobody changes identity or position. Slow restrained camera push toward the man, preserving spatial layout and support. The tree leaves and sleeves move slightly in the same wind direction. No rice, no rain of new grain from nowhere, no floating people, no morphing hands or tools, no sudden scene change, no dialogue, no music; quiet wind and light grain rustle only."
        ),
    },
    "HV02-MEDIUM": {
        "source": PROJECT / "assets/chatgpt-v001/KF-HARVEST-MAN-MEDIUM-C001.png",
        "seed": 12020802,
        "prompt": (
            "One continuous 5-second cinematic 3D animated-film MEDIUM shot, no cuts. Preserve the exact young adult man's face, black hair, off-white shirt, deep indigo vest, hands, single wooden winnowing shovel, village yard and late-afternoon sun from the supplied first frame. Both hands remain attached to the shovel handle; he completes one small forward-upward winnowing toss, then eases the shovel downward. Already-threshed golden WHEAT kernels rise briefly from the shovel and fall naturally in a curved stream near him; pale lightweight chaff drifts separately toward picture right. His smile grows slightly and his eyes follow the grain; cloth and tree leaves respond subtly to wind. Stable eye-level camera with barely perceptible push, no orbit or new person in foreground. No rice, corn, duplicate shovel, extra fingers, disappearing handle, frozen grain, impossible pile growth, dialogue, singing or music; soft wind and grain rustle only."
        ),
    },
}

source_hash = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
for name, spec in SHOTS.items():
    src = spec["source"]
    dest = INPUT / f"{name}-firstframe.png"
    shutil.copy2(src, dest)
    wf = json.loads(SOURCE.read_text(encoding="utf-8"))
    wf["1"]["inputs"]["image"] = dest.name
    wf["14"]["inputs"]["prompt"] = spec["prompt"]
    wf["14"]["inputs"]["width"] = 1024
    wf["14"]["inputs"]["height"] = 576
    wf["14"]["inputs"]["length"] = 124
    wf["15"]["inputs"]["noise_seed"] = spec["seed"]
    wf["23"]["inputs"]["filename_prefix"] = f"homecoming/harvest/{name}-C001"
    (WF / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
    (WF / f"{name}.prompt.txt").write_text(spec["prompt"], encoding="utf-8")
    (WF / f"{name}.input.json").write_text(json.dumps({
        "source": str(src),
        "sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
        "runtime_input": str(dest),
        "source_workflow": str(SOURCE),
        "source_workflow_sha256": source_hash,
        "method": "MiniMax H3 FL2VA explicit first frame via isolated local ComfyUI",
        "seed": spec["seed"],
        "width": 1024, "height": 576, "length_frames": 124, "fps": 24,
        "steps": 20,
        "audio": "generation environment candidate only; final MV uses source music",
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(name, "prepared", flush=True)
