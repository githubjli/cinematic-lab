$ErrorActionPreference='Stop'
$localRoot=Split-Path -Parent $PSScriptRoot
$runtimeRoot=Join-Path $localRoot 'local-production-v001/runtime'
$sharedRoot='C:/Users/76797/Desktop/chatgpt/aivideo/ComfyUI_windows_portable'
foreach($part in @('user','input','output','temp','cache')) {New-Item -ItemType Directory -Force -Path (Join-Path $runtimeRoot $part) | Out-Null}
$env:PYTHONDONTWRITEBYTECODE='1'
$env:HF_HOME=Join-Path $runtimeRoot 'cache/hf'
$env:TORCH_HOME=Join-Path $runtimeRoot 'cache/torch'
$env:HF_HUB_OFFLINE='1'
$env:TRANSFORMERS_OFFLINE='1'
$env:TMP=Join-Path $runtimeRoot 'temp'
$env:TEMP=$env:TMP
& "$sharedRoot/python_embeded/python.exe" -s "$sharedRoot/ComfyUI/main.py" --listen 127.0.0.1 --port 8197 --disable-auto-launch --disable-all-custom-nodes --disable-api-nodes --base-directory $runtimeRoot --extra-model-paths-config "$PSScriptRoot/model-paths.yaml" --user-directory "$runtimeRoot/user" --input-directory "$runtimeRoot/input" --output-directory "$runtimeRoot/output" --temp-directory "$runtimeRoot/temp"
