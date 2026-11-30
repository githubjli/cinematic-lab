"""Append narrowly scoped verified readiness evidence with pre-write backups."""
from pathlib import Path
import os
import shutil

ROOT = Path('C:/Users/76797/Desktop/chatgpt/Codex-Memory')
BACKUP = ROOT/'90-维护记录/备份/cinematic-tools-20261130-v001'
SOURCE = 'C:/Users/76797/Desktop/chatgpt/cinematic-lab/docs/local-storyboard-tools-readiness-20261130-v001.md'
updates = {
    '60-环境与工具/本机环境与代理.md': f'''

## cinematic-lab 分镜工具实测 2026-11-30

- scope: project:cinematic-lab / this-windows-machine；status: observed；source: `{SOURCE}`。
- 当日Blender4.2.23工厂启动、Python建场景、blend保存和CPU单帧渲染通过；沙箱内访问错误而经平台审批的沙箱外运行成功，不能将该错误当作软件损坏。
- FFmpeg7.1/9.0.1、FFprobe、应用Python3.12.14/Pillow13.0.0及中文字体当日通过；三秒占位视频实测24fps/72帧。实际路径随应用更新可能变化，使用前现查。
- 所查常见位置未发现Krita/Storyboarder，Blender所查脚本目录未发现Storypencil；不是全盘缺失证明。GP/VSE只验证数据建立，未测GUI手绘和完整分镜工程。
- 只读复用同级程序，缓存/产物落cinematic-lab；未安装、未运行AI/付费生成。此结果不代表人物动画或成片质量通过。
''',
    '00-入口/记忆索引.md': '\n2026-11-30｜cinematic-lab分镜工具核对由[[本机环境与代理]]路由；仅当日实测，路径与安装状态使用前回源核实。\n',
    '90-维护记录/变更记录.md': f'\n- 2026-11-30｜scope: project:cinematic-lab / this-windows-machine｜status: observed｜登记本地分镜工具实测及缺口，不推广为全局工作流。来源：`{SOURCE}`。环境条目、索引、变更记录写前重读并备份；不复制媒体或敏感配置。\n',
}
originals = {name:(ROOT/name).read_bytes() for name in updates}
for name, addition in updates.items():
    if addition.strip() in originals[name].decode('utf-8-sig'):
        raise RuntimeError(f'Already recorded: {name}')
if BACKUP.exists():
    raise RuntimeError('Backup exists; review current memory before another update')
for name in updates:
    backup = BACKUP/name
    backup.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(ROOT/name,backup)
for name,addition in updates.items():
    target=ROOT/name
    if target.read_bytes()!=originals[name]:
        raise RuntimeError(f'Concurrent edit detected: {name}')
    temporary=target.with_name(target.name+'.cinematic-tools-v001.tmp')
    if temporary.exists():
        raise RuntimeError('Existing temporary file')
    temporary.write_bytes(originals[name]+addition.encode('utf-8'))
    os.replace(temporary,target)
print('Updated 3 memory files; backup:',BACKUP)
