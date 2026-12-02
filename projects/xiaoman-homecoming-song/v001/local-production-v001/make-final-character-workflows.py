from pathlib import Path
import hashlib
import json
import shutil
import subprocess

here = Path(__file__).resolve().parent
runtime_input = here / "runtime/input"
workflows = here / "character-workflows"
source = Path("C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/comma-spring-field/v001/local-production-v001/workflows/SP02-I2V.api.json")
ffmpeg = Path("C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/ffmpeg.exe")
shots = [
    ("CHV06-RETURN-GREEN-CONT", "CHV02-RETURN-GREEN",
     "One continuous cinematic animated-film shot continuing the supplied first frame without a cut. Preserve exactly one young woman with a low braid, red shirt and indigo vest, the same tree, crops, pathway and sunlight. She takes two more gentle steps, looks toward the distant village and lets her hand leave the crop leaves. Side-follow camera moves steadily with her. Keep feet grounded and plants attached to the soil. No new person, costume or location, no speech or music."),
    ("CHV07-HANDOFF-CONT", "CHV05-HANDOFF",
     "One continuous cinematic animated-film shot continuing the supplied first frame without a cut. Preserve exactly two people, one older drummer on picture left and one young woman in red shirt, indigo vest and low braid on picture right. The woman already holds the one wooden drumstick in her right hand. She lowers the stick slightly and shares a small smile with the elder. The older man answers with a tiny nod; both remain in their exact positions. Keep the one waist drum and courtyard gate fixed. Very slow camera push. No new stick, hand, person, costume or location; no speech or music."),
]
for index, (name, previous, prompt) in enumerate(shots, 6):
    video = here / "character-runs" / previous / "candidate.mp4"
    assert video.exists(), video
    input_image = runtime_input / f"{name}-firstframe.png"
    subprocess.run([str(ffmpeg), "-y", "-v", "error", "-sseof", "-0.08", "-i", str(video),
                    "-frames:v", "1", str(input_image)], check=True)
    wf = json.loads(source.read_text(encoding="utf-8"))
    wf["1"]["inputs"]["image"] = input_image.name
    wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
    wf["15"]["inputs"]["noise_seed"] = 12021000 + index
    wf["23"]["inputs"]["filename_prefix"] = f"homecoming/characters/{name}-C001"
    (workflows / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
    (workflows / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
    (workflows / f"{name}.input.json").write_text(json.dumps({
        "source_video": str(video), "source_sha256": hashlib.sha256(video.read_bytes()).hexdigest(),
        "first_frame": str(input_image), "first_frame_sha256": hashlib.sha256(input_image.read_bytes()).hexdigest(),
        "source_workflow": str(source), "model": "MiniMax H3 FL2VA pruned int8",
        "width": 1024, "height": 576, "frames": 124, "fps": 24, "steps": 20,
        "seed": 12021000 + index,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(name, "prepared", flush=True)
