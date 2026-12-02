from pathlib import Path
import hashlib
import json
import shutil

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
INPUT = HERE / "runtime/input"
WF = HERE / "character-workflows"
SOURCE = Path("C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/comma-spring-field/v001/local-production-v001/workflows/SP02-I2V.api.json")
INPUT.mkdir(parents=True, exist_ok=True)
WF.mkdir(parents=True, exist_ok=True)
SHOTS = [
    ("CHV01-RETURN-RIDGE", "KF-STORY01-RETURN-RIDGE-C001.png", "Preserve the exact one young returning woman, red shirt, indigo vest, low braid, loess road and distant village from first frame. She takes two small natural walking steps toward the village, then turns her head slightly toward an offscreen distant drum sound. Feet stay on road, braid and loose fabric move gently. Camera slowly follows behind at same low height, terrain stays fixed. No extra person or dress change, no mouth singing; wind only."),
    ("CHV02-RETURN-GREEN", "KF-STORY02-RETURN-GREEN-C001.png", "Preserve the exact same one young woman, clothing, face, low braid and green crop path from first frame. She walks two unhurried steps forward while fingertips lightly graze only the existing nearest leaves; leaf tips bend subtly then return, no plant sticks to hand. Tree-filtered sunlight moves over vest, distant ridge stable. Gentle side-follow camera. No extra people, no crop transformation, no speech; leaves and footsteps only."),
    ("CHV03-RETURN-LANE", "KF-STORY03-RETURN-LANE-C001.png", "Preserve the exact same one young woman in red shirt, indigo vest and low braid, standing on the existing village lane near the same stone wall and single red cloth. She notices the red cloth: a small pause, tiny inhale and soft eye turn toward image right, then one modest step toward the open square. Her hand rests at upper chest and lowers slightly; feet grounded. Slow camera push from behind-left. Red cloth flutters once, no second cloth or drum troupe appears. No dialogue; wind only."),
    ("CHV04-DRUM-TROUPE", "KF-STORY04-DRUM-TROUPE-C001.png", "Preserve EXACTLY FIVE separate adult waist drummers and their existing faces, headwear, clothes, one waist drum and two sticks each from first frame. They advance one short synchronized step toward camera, then the tall central young leader brings both sticks down for one clear drum strike; the others make small staggered matching gestures. Every drum remains strapped at waist, sticks remain in correct hands and do not multiply, feet contact ground; red ribbons and dust move with action. Camera tracks backward smoothly at same height, no orbit. No sixth person, no costume changes, no speech or song; two low waist-drum hits only."),
    ("CHV05-HANDOFF", "KF-STORY05-HANDOFF-C001.png", "Preserve EXACTLY TWO people, the older drummer at picture left with dark cap, gray beard and one waist drum, and the young returning woman at picture right with red shirt, indigo vest and low braid. The elder gently moves ONE short wooden drumstick handle toward her already open hand; she reaches a few centimeters and closes fingers around the same handle while he loosens his fingers, ending with stick in her hand. Their warm restrained smiles remain recognizable. Keep all other hands natural and the drum fixed on the elder's waist. Stable eye-level camera with tiny push, same courtyard gate and late sun. No extra stick, person or drum, no touching hands through each other, no dialogue; soft cloth and foot ambience only."),
]
for index, (name, file, action) in enumerate(SHOTS, 1):
    src = PROJECT / "assets/chatgpt-v001" / file
    dest = INPUT / f"{name}-firstframe.png"
    shutil.copy2(src, dest)
    prompt = "One continuous cinematic 3D animated-feature shot, no cuts. " + action
    wf = json.loads(SOURCE.read_text(encoding="utf-8"))
    wf["1"]["inputs"]["image"] = dest.name
    wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
    wf["15"]["inputs"]["noise_seed"] = 12021000 + index
    wf["23"]["inputs"]["filename_prefix"] = f"homecoming/characters/{name}-C001"
    (WF / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
    (WF / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
    (WF / f"{name}.input.json").write_text(json.dumps({
        "source": str(src), "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
        "runtime_input": str(dest), "source_workflow": str(SOURCE),
        "source_workflow_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "model": "MiniMax H3 FL2VA pruned int8", "width": 1024, "height": 576,
        "frames": 124, "fps": 24, "steps": 20, "seed": 12021000 + index,
        "generated_audio": "environment only; final MV music replaces it",
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(name, "prepared", flush=True)
