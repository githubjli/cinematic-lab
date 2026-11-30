# 小满V010第一集：导演分镜候选

2026-11-30。用户确认以《橱窗里的我》为本轮依据。当前阶段交付为开场9镜；完整25镜合同已写出，图像未全部返回，不是整集分镜完成。

## 打开审看

| 文件 | 内容 |
|---|---|
| `output/partial-opening-9/storyboard-overview-v001.png` | 开场9镜总看板 |
| `output/partial-opening-9/pdf/xiaoman-ep001-storyboard-v001.pdf` | 3页逐镜图，含镜头、表情、视线、动作、对白及控制项 |
| `output/partial-opening-9/paper-animatic-55s-silent-v001.mp4` | 1280×720 / 24fps / 55秒纸上无声预演；静图停留，不是动画成片 |
| `output/partial-opening-9/storyboard-layered-v001.kra` | Krita原生看板：9镜独立图片层、注释层、纸层，共11层 |
| `output/partial-opening-9/storyboard-layered-v001.ora` | 开放图层交接格式 |
| `SHOT-CONTRACTS.md`、`source/shot-contracts-v001.json` | 完整25镜160秒计划，尚未对白实测 |
| `output/blender/window-spatial-blocking-v001.blend` | 橱窗内外空间灰模，两角度预览；无玻璃倒影或动画 |

Krita便携程序在仓库`.tools/krita-5.3.5/krita-x64-5.3.5/bin/krita.exe`。启动后“文件→打开”选择上述KRA，在图层面板选择对应镜号可移动/重画。注释是栅格图层，准确文字源保留JSON，修改文字后可用脚本重排；未声称为可编辑文本层或原生分镜Docker时间线。

建议审看顺序：先总看板检查事件读法，再看逐镜对白/表情，最后看55秒预演判断停留是否合适。该片段止于价格触发旧事，回忆和结尾尚缺图，不可作为完整故事节奏通过。

## 来源和复用

- [立项与门禁](BRIEF.md)、[来源优先级](source/SOURCE-PRIORITY.md)、[审查记录](review/REVIEW.md)。
- 实际内置imagegen提示词及参考顺序：`source/generation-prompts-v002.json`；参考和源文件哈希：`source/input-hashes-v001.json`；输出哈希：`source/artifact-manifest-v001.json`。
- 原始生成整图保留`generated/`，选用A图裁成开场9镜。图像生成使用内置工具，未使用CLI/API回退。模型内部版本、种子和成本未知。
- 图片、PDF、视频、原始附件与KRA保留本地，Git保存文档、源稿、JSON和脚本；克隆仓库不会自动取得媒体。
- 不修改同级xiaoman-onstage或animation-lab。未替换现有160秒粗剪，未新增付费视频、配音或外部发布。

## 重建

使用本机应用附带Python及Pillow/ReportLab/pypdf，路径随应用更新需现查。

1. 完整三张生成图放`generated/sheet-A-v001.png`、`sheet-B-v001.png`、`sheet-C-v001.png`；缺图时脚本只重建合同并报告缺项，不用占位图冒充新镜。
2. `tools/build_storyboard.py --video --krita`重建完整25镜；需已核对Krita/FFmpeg路径。原件和候选不得覆盖，改动生成图先升版本。
3. `tools/verify_outputs.py`检查完整包；当前阶段包用`--partial`验证。
4. 用Poppler渲染PDF，实际检查各页排版；`tools/provenance.py`更新哈希。技术通过与导演审查分开。

后续：B、C因长时间无返回已结束本地等待执行器，上游状态未知，不承诺后台自动完成。后续独立续做并逐镜审查后出完整25镜，再按反馈补反打、拿放布、拍照/打字等起止关键姿势。先以实际对白重计时，再决定是否锁160秒。
