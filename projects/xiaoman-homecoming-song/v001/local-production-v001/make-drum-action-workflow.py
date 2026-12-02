from pathlib import Path
import hashlib
import json
import shutil

here = Path(__file__).resolve().parent
project = here.parent
source = here / "character-workflows/CHV08-DRUM-TWO-SHOT.api.json"
name = "CHV09-DRUM-LOW-LUNGE"
image = project / "assets/style-rebuild-v002/CHV09-DRUM-LOW-LUNGE-C001.png"
input_image = here / "runtime/input" / f"{name}-firstframe.png"
shutil.copy2(image, input_image)
prompt = (
    "One continuous cinema-grade stylized 3D animated-film shot, no cuts. Preserve exactly ONE tall young male waist-drum performer, his white Shaanbei head towel, cream shirt, dark vest, one securely strapped red waist drum, one wooden stick in EACH hand, and the same earthen village square. "
    "Start from the existing wide low lunge with both feet grounded. In one controlled action phrase he shifts weight from the bent front leg to center, rises through the hips and chest, takes ONE strong lateral side-step, then plants the foot and brings the near-hand stick down to strike his own drum once. The far arm opens outward for balance; narrow red silk streamers remain tied to stick ends and trail behind the arms. End in a grounded wide stance with the sticks still in his hands. "
    "The motion is driven by feet, knees, hips, torso and shoulders, not just wrist tapping. Maintain the same face and waist-drum position; no floating feet, loose drum, extra sticks, duplicate person, impossible jump, scene change, singing or dialogue. Stable eye-level camera with a small side-follow."
)
wf = json.loads(source.read_text(encoding="utf-8"))
wf["1"]["inputs"]["image"] = input_image.name
wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
wf["15"]["inputs"]["noise_seed"] = 12020211
wf["23"]["inputs"]["filename_prefix"] = f"homecoming/style-v002/{name}-C001"
folder = here / "character-workflows"
(folder / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
(folder / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
(folder / f"{name}.input.json").write_text(json.dumps({
    "source": str(image), "source_sha256": hashlib.sha256(image.read_bytes()).hexdigest(),
    "runtime_input": str(input_image), "runtime_input_sha256": hashlib.sha256(input_image.read_bytes()).hexdigest(),
    "model": "MiniMax H3 FL2VA pruned int8", "width": 1024, "height": 576,
    "frames": 124, "fps": 24, "steps": 20, "seed": 12020211,
    "action_reference": ["C:/Users/76797/Downloads/stodownload (35).mp4", "C:/Users/76797/Downloads/stodownload (34).mp4"],
    "reference_role": "observed choreography, not directly provided to I2V model",
}, ensure_ascii=False, indent=2), encoding="utf-8")
print(name, "prepared", flush=True)
