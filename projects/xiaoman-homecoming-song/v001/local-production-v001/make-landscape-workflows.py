from pathlib import Path
import hashlib
import json
import shutil

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
RUNTIME = HERE / "runtime"
INPUT = RUNTIME / "input"
WF = HERE / "landscape-workflows"
SOURCE = Path("C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/comma-spring-field/v001/local-production-v001/workflows/SP02-I2V.api.json")
INPUT.mkdir(parents=True, exist_ok=True)
WF.mkdir(parents=True, exist_ok=True)
COMMON = ("One continuous cinematic 3D animated-feature shot, no cuts. Preserve the supplied first frame's exact architecture, terrain, vegetation, weather, light direction and color palette. Do not create people, animals, new houses, instruments or text. No sudden season change, no dissolving geometry, no collage. Stable realistic ground and horizon. ")
SHOTS = [
    ("LS01-RIVER", "BG01-YELLOW-RIVER-C001.png", "Wide elevated camera glides very slowly forward and slightly left along the river bend. Subtle real water flow and glints; nearby grasses move lightly in wind. Distant loess ridges remain fixed and coherent. Only gentle river and wind ambience."),
    ("LS02-RIDGE", "BG03-LOESS-RIDGE-ROAD-C001.png", "Low camera tracks forward along the visible earthen road toward the distant village; foreground grass passes with natural parallax while distant hills stay stable. Soft wind moves sparse grasses, no new person appears. Warm low sun stays fixed; wind ambience only."),
    ("LS03-FIELD", "BG06-SORGHUM-CORN-FIELD-C001.png", "Camera moves gently along the existing path between mature red sorghum and golden corn, revealing the field depth with foreground parallax. Seed heads and leaves sway softly, bundled stalks stay grounded. No harvested corn or grain flies from nowhere; wind through crops only."),
    ("LS04-GREEN", "BG07-GREEN-CROPS-TREES-C001.png", "A slow smooth tracking move beneath the tree edge along the crop path. Sunlight passes naturally through existing leaves, dappled shadows travel across the path as branches sway; green rows and distant loess hills hold their shape. Leaves rustle and distant wind only."),
    ("LS05-HARVEST", "BG08-HARVEST-CORNER-C001.png", "Slow low camera push past the already stacked corn cobs and tied red sorghum beside the wall; strong tree-leaf shadow play over woven mat and stone. Crops stay neatly arranged and physically supported, no magical falling produce. Light breeze and leaf ambience only."),
    ("LS06-LANE", "BG04-RED-CLOTH-LANE-C001.png", "Eye-level camera tracks slowly around the existing stone wall corner toward the village square. The single red cloth strip on the same wall lifts gently in a light breeze and settles; houses, wall and path remain geometrically stable. Do not make a person or a second red cloth. Wind and distant village ambience only."),
    ("LS07-SQUARE", "BG02-VILLAGE-SQUARE-C001.png", "Wide camera makes a restrained crane-down and forward move across the empty open earthen square toward the road behind it. Tree leaves flicker, sunlight stays left, long ground shadows stay coherent. The square remains empty, no spontaneous crowd or props. Distant wind only."),
    ("LS08-THRESHOLD", "BG05-HOME-THRESHOLD-C001.png", "Camera slowly moves from outside through the open wooden gate toward the center of the empty courtyard, a calm arrival. Gate doors stay fixed open; tree leaves move gently and dappled sunlight touches the stone threshold. No people, no objects appear or vanish. Soft wind and leaves only."),
]

for index, (name, file, action) in enumerate(SHOTS, 1):
    src = PROJECT / "assets/chatgpt-v001" / file
    dest = INPUT / f"{name}-firstframe.png"
    shutil.copy2(src, dest)
    prompt = COMMON + action
    wf = json.loads(SOURCE.read_text(encoding="utf-8"))
    wf["1"]["inputs"]["image"] = dest.name
    wf["14"]["inputs"].update(prompt=prompt, width=1024, height=576, length=124)
    wf["15"]["inputs"]["noise_seed"] = 12020900 + index
    wf["23"]["inputs"]["filename_prefix"] = f"homecoming/landscapes/{name}-C001"
    (WF / f"{name}.api.json").write_text(json.dumps(wf, ensure_ascii=False, indent=2), encoding="utf-8")
    (WF / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
    (WF / f"{name}.input.json").write_text(json.dumps({
        "source": str(src), "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
        "runtime_input": str(dest), "source_workflow": str(SOURCE),
        "source_workflow_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "model": "MiniMax H3 FL2VA pruned int8", "width": 1024, "height": 576,
        "frames": 124, "fps": 24, "steps": 20, "seed": 12020900 + index,
        "generated_audio": "environment only; final MV music replaces it",
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(name, "prepared", flush=True)
