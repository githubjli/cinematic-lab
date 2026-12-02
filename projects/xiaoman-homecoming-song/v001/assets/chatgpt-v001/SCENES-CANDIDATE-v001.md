# MV 场景候选记录 v001

2026-12-02。均为 ChatGPT 内置 image_gen 生成的无人场景，16:9 静帧候选；未作视频运动或导演最终审查。`transparent_background=false`，其他内部生成参数未知。参考职责见准确提示词；所有图与旧候选保留。

| 输出 | SHA-256 | 参考图上传顺序 | 职责 |
| --- | --- | --- | --- |
| `BG03-LOESS-RIDGE-ROAD-C001.png` | `AD07904AE95D98713F7EE133CCE174F097C2A9437B79D5A0A5D379A6D9E9ACE3` | BG01-YELLOW-RIVER-C001.png | 归乡长路 |
| `BG04-RED-CLOTH-LANE-C001.png` | `69BA050346688C044027E406954BFBA932586A5E12255FE267D0B21C15932378` | BG02-VILLAGE-SQUARE-C001.png | 村巷、红绸露墙 |
| `BG05-HOME-THRESHOLD-C001.png` | `FEAB375A891A12452EEC2CEEBF6F26692AFA5BC8C563451D4FDC0EE0445DAA22` | BG02-VILLAGE-SQUARE-C001.png → BG04 临时生成文件 | 门前、交槌预演空间 |
| `BG06-SORGHUM-CORN-FIELD-C001.png` | `3D7BF5150D195852FAE4EBC56D273287EF8D98A4C4E9AFCE0AFF6A32803E0A7A` | BG03-LOESS-RIDGE-ROAD-C001.png | 高粱、玉米田 |
| `BG07-GREEN-CROPS-TREES-C001.png` | `E10110C03CC2453775ACF39E33DC8E1E05A76DA5657781E29898F2A0EBB8C699` | BG03-LOESS-RIDGE-ROAD-C001.png | 绿庄稼、树林、穿叶阳光 |
| `BG08-HARVEST-CORNER-C001.png` | `DDBC2E6AD54F06054A35085F0E58B567803AA91964EE27AF9871316185233CA3` | BG04-RED-CLOTH-LANE-C001.png | 收获后生活细节 |

BG05 的第二参考输入是 BG04 在生成默认目录中的原始文件 `C:/Users/76797/.codex/generated_images/01a13399-2465-7b82-8bd9-47667f588eb3/exec-78c4d90d-47f9-43d9-8cf2-98fb4fafdd03.png`，与归档 BG04 哈希相同。

## 准确提交提示词

### BG03-LOESS-RIDGE-ROAD-C001.png

```text
Use case: stylized-concept. New 16:9 empty cinematic animated-film environment master: an old walkable earthen road winding along a rounded ridge of China's Loess Plateau toward a small distant rural village. This is the song's remembered long road and viewpoint for someone calling from the ridge. Foreground compacted earth path with sparse golden grasses and eroded edges; midground rolling loess liang and mao hills; far horizon with modest village roof silhouettes, visually connected to the supplied Yellow River environment but no river in this shot. One coherent continuous path with space for a future lone walker, and a visible direction toward the village. Warm late-afternoon sun from frame left, restrained blue/indigo distance and tactile ochre soil. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/BG01-YELLOW-RIVER-C001.png) ONLY for loess geography, feature-animation rendering, color grade and sun direction; this is a new nearby location, not a copy of its riverbank. Premium sculpted 3D animated-film material and cinematic depth, not a flat painting or generic Western desert. Entire scene EMPTY of people, animals, vehicles, drums, signage and text. No Grand Canyon mesa, no jagged mountains, no palace or tourist street.
```

### BG04-RED-CLOTH-LANE-C001.png

```text
Use case: stylized-concept. New 16:9 EMPTY cinematic animated-film environment master at the edge of the same contemporary northern Chinese Loess Plateau village as reference image 1. A narrow but walkable earthen village lane bends behind a low rough stone-and-loess wall, with modest lived-in plaster houses and simple wooden gates; a small length of vermilion red cloth first peeks from behind one exact wall corner, lightly caught by wind, hinting that a waist-drum troupe is nearby. The cloth is the sole red accent, not a festival street. The lane opens in the distance toward the village square, with coherent direction and clear ground plane for a future walking character. Warm late-afternoon side sun, textured earth, soft indigo shadows, tactile film-quality sculpted 3D feature-animation lighting and material, autumnal restrained ochre palette. Camera human eye level 35mm, useful foreground wall for a reveal shot, midground turning path, distant open square. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/BG02-VILLAGE-SQUARE-C001.png) is the nearby village's established material, architecture, sunlight and terrain direction; create a distinct adjacent lane, not the same square. No people, no animals, no drums or sticks, no duplicated houses, no lanterns, no palace, no tourist village, no text or signage.
```

### BG05-HOME-THRESHOLD-C001.png

```text
Use case: stylized-concept. New 16:9 EMPTY cinematic animated-film environment master for the emotional final song moment at a modest contemporary rural home threshold in the same northern Chinese Loess Plateau village. View from just outside a simple wooden courtyard gate into a small quiet earthen courtyard, low weathered stone-and-plaster wall, one old wooden bench, a practical clay water jar, a little swept ground and a glimpse of rolling loess hills beyond. Keep the center and near doorway clear for TWO future adult characters to face each other and transfer a small drumstick hand to hand; ensure readable ground, doorway width, no objects blocking hands. Warm late-afternoon amber sun from left, tactile plaster, wood and compacted earth, restrained red cloth tied on a distant wall matching the lane's accent, soft cinematic shadows, premium sculpted 3D feature-animation materials. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/BG02-VILLAGE-SQUARE-C001.png) ONLY for architectural family, warm lighting and village world continuity; reference image 2 (C:/Users/76797/.codex/generated_images/01a13399-2465-7b82-8bd9-47667f588eb3/exec-78c4d90d-47f9-43d9-8cf2-98fb4fafdd03.png) for adjacent lane wall material and red-cloth color. A new specific home, not copied facade. No people, no instruments, no drumstick yet, no animals, no text, no palace, no festival stage, no duplicate doors.
```

### BG06-SORGHUM-CORN-FIELD-C001.png

```text
Use case: stylized-concept. New EMPTY 16:9 cinematic 3D animated-feature landscape master in the same contemporary Loess Plateau village world as reference image 1. Early autumn harvest on a broad gently terraced loess hillside: mature deep-red sorghum heads in one generous foreground field, golden corn plants with full ears in a neighboring midground strip, several orderly gathered corn stalk sheaves at the edge of a clear walking path, distant soft ochre ridges and a small glimpse of the village. Show abundance, warm homecoming and real agricultural texture without making every plant the same height or repeating a procedural pattern. Some living green leaves remain among the golden crops. Late-afternoon sunlight glows through seed heads, amber rim light, tactile soil and woven plant fibers, controlled deep indigo shadows, cinematic depth and subtle breeze-ready shapes. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/BG03-LOESS-RIDGE-ROAD-C001.png) is ONLY for the rounded loess terrain, spatial direction and sun/color continuity; create a distinct nearby fertile field. Leave a clear path for future human movement and a useful foreground/midground/backdrop separation. Absolutely no people, animals, drums, vehicles, text, giant corn, giant sorghum, American canyon mesas or festival decorations.
```

### BG07-GREEN-CROPS-TREES-C001.png

```text
Use case: stylized-concept. New EMPTY 16:9 cinematic 3D animated-feature environment master for the same early-autumn Loess Plateau homecoming MV, but emphasizing the LIFE-GREEN agricultural side of the region. A gentle fertile field of varied green crops beside a compacted dirt footpath leading toward distant ochre loess ridges, bordered by a small believable grove of mature deciduous trees with green and a few early golden leaves. Warm late-afternoon sunlight visibly passes through the leaves, producing shafts of light, dappled moving-shadow patterns on the path, translucent foliage edges and cinematic atmospheric depth; the light has clear physical direction from frame left and remains warm, with cool indigo shadows. Leave an open walkable middle ground for one future person and near foreground plants for parallax. The crops must read as planted rows and living leaves, not a tropical jungle or uniform grass carpet; a modest village edge may appear only in far distance. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/BG03-LOESS-RIDGE-ROAD-C001.png) ONLY for the same rounded loess ridges, sunlight direction and tactile premium animation rendering; this is a distinct lush nearby field. No people, animals, drums, vehicles, text, fantasy forest, dense American hardwood wilderness, palace or tourist elements.
```

### BG08-HARVEST-CORNER-C001.png

```text
Use case: stylized-concept. New EMPTY 16:9 cinematic animated-feature close-to-medium environment master in a modest contemporary Loess Plateau village: a quiet harvest corner beside a low stone courtyard wall, with several neatly tied bundles of deep red sorghum heads drying and a modest stack of golden corn cobs and husks arranged on a woven reed mat, a few intact green leaves and a path continuing beyond toward the village. This is a lived-in aftermath of harvest, not an abundance advertisement or decorative festival set. Strong warm late-afternoon sunlight filters through nearby green-and-gold tree foliage, casting delicate dappled leaf shadows across corn, rough plaster, stone and swept earth; layered tactile materials and soft cinematic depth, coherent with Xiaoman-compatible 3D animated film quality. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/BG04-RED-CLOTH-LANE-C001.png) ONLY for the village stone/plaster material, scale, location and late-sun direction; create a new adjacent harvest detail, not the same lane facade. Keep plant structures botanically plausible, with corn cobs separate from sorghum panicles; no giant or mashed mixed crop. No people, animals, drums, utensils in hands, trucks, text, signs or fantasy architecture.
```

## 初步目检与下一关

BG03 有清晰长路和村落指向；BG04 红布从固定墙角露出，能够做揭示镜头；BG05 门前有两人交接空间。BG06 高粱与玉米比例、田间路可读；BG07 保留绿植与穿叶斜阳；BG08 收获物与村巷相邻。以上只代表静帧目检，地理/作物细节仍需专业审查。BG06–BG08 属早秋丰收段：同一时间线以已成熟作物与仍绿的田块共存解释，不剪成突然换季。

下一关是音乐逐段计时、选角锁卡、鼓/槌道具、首帧合成和短镜头运动测试。
