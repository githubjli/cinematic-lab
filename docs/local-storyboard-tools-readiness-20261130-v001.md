# 本地分镜工具核对结果

核对日期：2026-11-30。当前可以运行Python中文排版、FFmpeg占位动态分镜及Blender脚本白模。Krita、Storyboarder、Storypencil尚未核验为已安装可用。此次未安装软件、未下载模型、未运行付费或AI生成。

## 工具状态

| 工具 | 本轮核验结果 | 可承担任务 | 使用边界 |
|---|---|---|---|
| Blender 4.2.23 LTS | 沙箱外启动成功；Python建场景、保存blend、Cycles CPU单帧渲染通过 | 机位、布局、简单物件与白模预演 | 沙箱内启动返回-1073741790，不能据此判断软件损坏；GUI交互与角色动画未测 |
| Grease Pencil / VSE | 通过Blender Python建立Grease Pencil及序列编辑器数据 | 二维/三维预演的基础组件 | 尚未实测手绘、时间线编辑或完整分镜工程 |
| Storypencil | 已检查的Blender脚本目录未找到 | 安装与版本匹配核验后再考虑 | 不将Blender自带GP/VSE等同Storypencil已安装 |
| Krita | PATH、常见安装目录、卸载注册信息及所查工具目录未发现 | 若需要手绘分镜、原生注释和PDF/SVG导出，再部署 | 这不是所有磁盘全量扫描，不能断言本机任何位置都没有便携版 |
| Storyboarder | 同上未发现 | 可作为专项备选 | 本轮不安装、不核验商业使用条款 |
| FFmpeg 7.1 | 版本查询、中文PNG序列编码成功 | 抽帧、计时占位分镜、合成 | 未验证本轮音轨或硬件加速 |
| FFmpeg / FFprobe 9.0.1 | 版本查询及媒体探测成功 | 技术规格检查 | 独立记录实际二进制，不混写两套版本 |
| Python 3.12.14 / Pillow 13.0.0 | 解释器、中文字体、PNG输出成功 | 看板排版与标注数据处理 | 使用当前应用运行时绝对路径；PATH中的WindowsApps别名不作已可运行解释器 |
| 033看板脚本 | 语法可解析，20项标注与两份原片、高清历史看板均存在 | 延续已有看板样式与数据结构 | 本轮没有重跑或覆盖033基线；新故事仍需提供图像或制作粗分镜 |

## 已运行的小样

- 三张中文占位PNG→H.264 MP4，FFprobe实测640×360、24fps、72帧、3.000000秒，无声音。仅验证图片序列与编码路径，不是已制作故事。
- Blender工厂启动→基础立方体/地面/相机/灯光→保存工程→384×216、4采样、CPU渲染。已查看输出，基础构图和渲染成立；低采样有噪点，不作为审美样片。
- Grease Pencil数据、序列编辑器数据建立成功；未据此宣称Storypencil、手绘或完整animatic流程通过。

脚本、准确命令、返回码、输出哈希与日志见[实验目录](../experiments/storyboard-tool-audit-20261130/v001/)。核心记录：[audit-result.json](../experiments/storyboard-tool-audit-20261130/v001/audit-result.json)。输出与缓存仅留本地，未改动同级仓库。

## 运行位置

- Blender：`C:/Users/76797/Desktop/chatgpt/aivideo/tools/blender/blender-4.2.23-windows-x64/blender.exe`。
- FFmpeg7：`cinematic-lab/.tools/python/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe`。
- FFmpeg9/FFprobe：`C:/Users/76797/Desktop/chatgpt/aivideo/tools/avatar/Wan2GP/ffmpeg_bins/`。
- Python：本轮由应用工具返回的`OpenAI.CodexPrimaryRuntime.v26-1123-915-0.../dependencies/python/python.exe`；完整实际路径在JSON中。应用更新可能改变路径，使用前重新定位。
- 中文字体：`C:/Windows/Fonts/msyh.ttc`，已加载。

现有程序作为只读运行来源。Blender工厂配置、临时目录及用户数据目录均定向本实验runtime，不加载用户工程或修改程序配置。

## 下一步可执行范围

提供故事、人物与场景设定后，可以先产出3–5镜头的粗分镜数据、中文看板、占位计时视频和必要白模。若要直接操作Krita绘制并交付原生Krita工程，需先补安装与原生导出小样；不能把现有PNG看板当成Krita工程。

精细人物与场景画面另依赖实际视觉资产或生成工具，不能由本次基础工具通过推导已具备完整人物动画生产能力。
