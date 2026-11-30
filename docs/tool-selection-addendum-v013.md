# 工具选型补充 v013

2026-11-30。继承v012，本次只更新Krita安装和原生格式转换证据。

| 需求 | 本地实测 | 限制 |
|---|---|---|
| 分镜绘制与图层交接 | Krita 5.3.5便携版；`krita.com --version`为5.3.5 (git 1706bc8)；2层ORA导出KRA成功，ZIP内含maindoc与独立图层 | 未验证原生Storyboard Docker、手写笔、动画时间线和声音同步；不能等同正式分镜质量通过 |
| 角色/陈列物空间分隔 | Blender 4.2.23 LTS建立橱窗内外灰模、两角度CPU渲染并保存blend | 未实现玻璃反射、绑定或运动；只验证空间表达 |

Krita路径：`.tools/krita-5.3.5/krita-x64-5.3.5/bin/krita.exe`。下载自[KDE官方源](https://download.kde.org/stable/krita/5.3.5/krita-x64-5.3.5.zip)，便携ZIP SHA256：`9a14d5c6330516d803f8a67c7edde50a49261064ec1e0f8318c75f35dfcf3e50`。主程序Authenticode实测Valid，签名K Desktop Environment e.V.。ZIP哈希为本地计算，未宣称与独立官方哈希对照。

Windows正常平台运行格式转换成功；`QT_QPA_PLATFORM=offscreen`曾崩溃，不采用。Storypencil、Storyboarder未安装；不要求重复安装多套分镜工具。上述更新替代v012“常见位置未发现Krita”的状态。

证据：`projects/xiaoman-ep001-storyboard/v001/source/krita-format-probe.json`、`tools/krita-format-probe.py`、`source/blender-spatial-test.json`。安装成功与艺术、运动审查分别记录。
