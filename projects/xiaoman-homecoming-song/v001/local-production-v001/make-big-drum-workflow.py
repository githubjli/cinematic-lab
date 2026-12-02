from pathlib import Path
import hashlib
import json
import shutil

here = Path(__file__).resolve().parent
project = here.parent
source = here / "character-workflows/CHV08-DRUM-TWO-SHOT.api.json"
name = "CHV10-BIG-DRUM-SINGLE"
image = project / "assets/style-rebuild-v002/KF-BIG-DRUM-SINGLE-C001.png"
input_image = here / "runtime/input" / f"{name}-firstframe.png"
shutil.copy2(image, input_image)
prompt = (
    "One continuous cinematic stylized 3D animated-film medium-wide shot, no cuts. Preserve EXACTLY ONE young woman, her dark hair bun, muted red shirt, indigo vest, and exactly ONE large red barrel drum fixed on its heavy dark timber stand in the same village square. She holds one thick red padded mallet in each hand. "
    "From the supplied raised-mallet pose, she grounds both feet and rotates her shoulders and torso forward. Her raised right mallet travels in one clear descending arc to the center of the visible taut drumhead, visibly makes contact for one strong beat, then rebounds a short distance. Her left mallet remains down and ready; she does not strike twice. The drumhead flexes subtly on impact, and the drum stand remains completely planted without sliding. Her face shows concentration followed by a small release of energy. "
    "One restrained camera push toward the drumhead at the moment of impact. Keep two hands, two mallets, one drum, one stand, no extra person or instrument, no floating feet, no hand or mallet passing through the drum, no scene change, singing or dialogue. Only a single low drum impact and faint courtyard ambience in the generated source; final MV will use the original song."
)
wf = json.loads(source.read_text(encoding="utf-8"))
wf["1"]["inputs"]["image"] = input_image.name
wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
wf["15"]["inputs"]["noise_seed"] = 12020212
wf["23"]["inputs"]["filename_prefix"] = f"homecoming/style-v002/{name}-C001"
folder = here / "character-workflows"
(folder / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
(folder / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
(folder / f"{name}.input.json").write_text(json.dumps({
    "source": str(image), "source_sha256": hashlib.sha256(image.read_bytes()).hexdigest(),
    "runtime_input": str(input_image), "runtime_input_sha256": hashlib.sha256(input_image.read_bytes()).hexdigest(),
    "source_workflow": str(source), "source_workflow_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "model": "MiniMax H3 FL2VA pruned int8", "width": 1024, "height": 576,
    "frames": 124, "fps": 24, "steps": 20, "seed": 12020212,
    "reference_videos": ["C:/Users/76797/Downloads/179621453210469768.mp4", "C:/Users/76797/Downloads/stodownload (37).mp4"],
    "reference_role": "analyzed for drum scale and one-person strike; not supplied as model video input",
}, ensure_ascii=False, indent=2), encoding="utf-8")
print(name, "prepared", flush=True)
