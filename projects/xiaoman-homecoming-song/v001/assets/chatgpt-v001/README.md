# ChatGPT 出图候选 v001

年轻女性与男性群众批次、完整提示词及哈希见 [CAST-YOUNG-v001.md](CAST-YOUNG-v001.md)。

日期：2026-12-02。工具：内置 image_gen。三张图均为静态候选，未获导演采用，未做视频或声音审查。源图与人物身份分离，不能因文件存在认定镜头一致性成立。

| 文件 | 职责 | SHA-256 |
| --- | --- | --- |
| `BG01-YELLOW-RIVER-C001.png` | 黄河/黄土地貌空镜 | `EA91FD369106C472834C2E58A96E2AABC74BE7941E789E2A82456E89F1EA8DE5` |
| `BG02-VILLAGE-SQUARE-C001.png` | 可供鼓队入场的无人村口 | `B8D8D665DC9264DDC9E4C043AF319D0C5F127FA11C3ADF4F0509074B2EC30FE2` |
| `CH01-YOUNG-WOMAN-C001.png` | 年轻成年女性，单人定装候选 | `E8BF9538917084AA5477E0BE917ECEDDA510308007468BB79C0C72086C53F94C` |
| `CH01-YOUNG-WOMAN-C002-WHITE-SHIRT.png` | 同人白色软棉衬衫定装修订 | `375B048391A6220C7169BD94836009EFE651B4DE669246C0E6BFD59DCCA5C811` |
| `CH01-YOUNG-WOMAN-C003-LONG-LEGS.png` | 同人腿部比例修订 | `6B92DBBCEC57B3558EF527D44EE677ABA90C975E26D5D2D8DDB06271D44C78A1` |
| `CH02-YOUNG-MAN-C001.png` | 年轻高个男士初稿，手巾两端形状失败 | `E1B943E30B8482DDD816CA36CFF250E9C09E62F49AD8476DC25238FA5E74C995` |
| `CH02-YOUNG-MAN-C002-HEADSCARF.png` | 男士手巾、脸型与站姿修订 | `8B2F398E18D72650339C90E51FB031B2D3E8A9BCF9AE81394F69B225217994AB` |
| `CH03-VEST-WOMAN-C001.png` | 深靛蓝背心成年女性群众候选 | `1C2AEBDDB832ECFF1A0FCF30A5EBC2CAA9164505B66624FB17A5034195664B08` |
| `CH04-VEST-MAN-C001.png` | 陶棕背心中年男性群众候选 | `2E64C9A369FE39D2A4C4ECB895B29959C53DEA9E045FEEC26A5E452A5F0661C9` |
| `CH05-VEST-WOMAN-C001.png` | 橄榄棕背心年长女性群众候选 | `1677FCEB2ED03D6B85E94629ABC72D2298E63CD1C90389AFA1A1763A315E1E12` |
| `CH03-VEST-WOMAN-C002-RED-SHIRT.png` | 深靛背心女性：柔红衬衫、清瘦脸与手臂 | `14B8D3B01E5C9640E8AEDF26CA28648C097A1042DA7CBCCB005BC2E049337115` |
| `CH05-VEST-WOMAN-C002-RED-SHIRT.png` | 橄榄背心女性：柔红衬衫、清瘦脸与手臂 | `0FC9FD3AB1EF2D1975BDEC38DBCFCCF0A8ED6EF1C97CDED2A45937E807FABC10` |

参考图仅用于指定职责，不代表原项目角色进入本片。BG01 参考 `xiaoman-onstage/production/03-art/scenes/EP001-SC02-tailor/v002/SC02-MASTER-C002.png` 的材质/光照；参考本项目 `assets/SC01-RIVER-C001.png` 的冷暖色关系。BG02 参考同一 SC02 的材质/光照。CH01 参考 `xiaoman-onstage/production/03-art/characters/EP001-crowd/v001/HUTONG-C001.png` 的风格化等级，不复制人物身份。上传顺序与各提示词的 `Reference image 1/2` 一致。内置 image_gen 的种子、采样器等参数未知；`transparent_background=false`。

## 准确提交提示词：BG01

```text
Use case: stylized-concept. Asset: 16:9 cinematic animated-film environment master for a human-centered homecoming song sequence. Generate a completely new empty exterior panorama of the Yellow River winding through China's Loess Plateau. Reference image 1 (C:/Users/76797/Desktop/chatgpt/xiaoman-onstage/production/03-art/scenes/EP001-SC02-tailor/v002/SC02-MASTER-C002.png): style and tactile art direction ONLY—warm sculpted 3D feature-animation materials, lived-in natural detail, controlled film lighting; do not reproduce its tailor shop. Reference image 2 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/SC01-RIVER-C001.png): ochre/vermilion earth versus deep cool blue river COLOR RELATION ONLY; deliberately replace its flat-topped American desert mesas and generic canyon. Broad undulating Chinese loess ridges (liang and mao), erosion folds and deep valleys, sparse dry grass, occasional narrow terraced fields, big continuous landforms; a broad curving river below with subtle cool blue reflections as artistic color grading, not implausibly turquoise water. High cinematic wide shot from a reachable hillside, readable foreground soil/grass, midground river bend, layered far hills; late afternoon oblique warm sun, atmospheric depth, restrained indigo shadows, volumetric filmic light, rich but disciplined exaggerated color. Premium tactile stylized 3D animation matching Xiaoman's world, not flat painting or photographic drone footage. No people, no animals, no drums, no text, no signs, no city, no pagodas, no palace, no American Grand Canyon or tabletop cliffs. Keep geography coherent for future camera movement and cut to a village.
```

## 准确提交提示词：BG02

```text
Use case: stylized-concept. Asset: 16:9 empty cinematic animated-film village performance space background, separate from all characters. New scene in the same warm tactile 3D feature-animation world as reference image 1 (C:/Users/76797/Desktop/chatgpt/xiaoman-onstage/production/03-art/scenes/EP001-SC02-tailor/v002/SC02-MASTER-C002.png); use it ONLY for lighting, material quality, lived-in scale, and autumnal warmth, not its shop layout. A believable contemporary rural north-China loess village at late afternoon: broad gently sloping compacted-earth village threshing square with ample open foreground and clean walkable path for a future waist-drum troupe, modest earthen/plastered and stone-walled homes around edges, weathered wooden doors, a few utilitarian wires and simple modern details, a path leading uphill through village, loess ridges continuing beyond. A restrained single strip of red cloth tied at an edge as visual continuity, but no instruments or staged festival decorations. Gorgeous filmic oblique sun, ochre and warm vermilion highlights with cool indigo shadow accents, soft atmospheric distance, tactile handcrafted surfaces, expressive but coherent geometry. Camera eye level to slightly raised, 35mm widescreen composition with a clear empty central performance floor and useful depth for future tracking shot. No people, no animals, no drums, no trumpets, no crowds, no text, no lanterns, no palace, no tourist old town, no Mediterranean tile-roof village, no jagged alpine mountains, no duplicated architecture.
```

## 准确提交提示词：CH01

```text
Use case: stylized-concept. Asset: independent single-character casting and costume master, full-body and unobstructed against simple warm-neutral studio background; no environment. NEW adult woman from a contemporary rural north-China loess village, about 27–33, a waist-drum troupe member but shown without a drum or sticks for separate prop design. One person only. Her expression is genuinely content, playful confidence after returning home: relaxed slight closed-mouth smile, lifted cheeks, expressive brows, bright attentive eyes; mature adult face, neither childlike nor glamour model, natural asymmetry. Dynamic but easy standing pose with open hands visible, whole body including footwear and hair in frame. Sturdy believable rural everyday festival layers: washed indigo work jacket over cream cotton shirt, dark practical trousers, simple cloth shoes, one modest vermilion cloth accent tied around waist; weathered textiles with stitching and tactile material, no ornate costume or fake ethnic stereotype. Reference image 1 (C:/Users/76797/Desktop/chatgpt/xiaoman-onstage/production/03-art/characters/EP001-crowd/v001/HUTONG-C001.png) is STYLE ONLY for warmly sculpted 3D feature-film faces, mature adult body proportions, material texture and contained expression; do not copy any of its four people, specific outfits, tote, glasses, or identities. Cinematic soft key light with warm rim, 3D animated feature quality, coherent with Xiaoman's world, distinct silhouette and film-grade shading. No other character, no drum, no instruments, no village or landscape, no group card layout, no labels or text, no exaggerated huge baby eyes, no broad toothy grin, no modern fashion advertisement or glossy photorealism.
```

## 初步目检

- BG01：梁峁、河道、梯田及冷暖层次比旧版合理；河面仍明显偏蓝，属风格化候选。地貌真实性及与后续院落空间连接待审。
- BG02：中心活动空间清楚，通向村后的路可用于运动设计；建筑细节与黄土村落的地域准确性待审。
- CH01：单人全身、年龄与表情方向较旧版改善；形象与小满现有角色不能混用，服装作为新群众方案待审。

下一关：用户审定静态风格后，设计第二名群众、腰鼓/鼓槌/红绸独立道具，以及单镜合成；随后做运镜与动作小样。当前无付费外部视频提交。

## C002 服装修订，2026-12-02

用户要求白衬衫、柔软纹理。以 C001 为唯一编辑目标；原版保留。C002 目检：上衣已明确改为暖白棉衬衫，可见柔软褶皱和织纹；脸、发型、表情、身形、裤鞋及姿势基本延续。红色布带被保留。正式人物定装仍待用户审定。

准确提交提示词：

```text
Edit target: the supplied single full-body woman character image. Preserve the same adult woman's facial identity, warm satisfied expression, hairstyle, body proportions, open-handed pose, trousers, cloth shoes, neutral studio background, framing and Xiaoman-compatible cinematic 3D animation finish. Change the upper-body costume clearly: remove the heavy dark indigo jacket, and dress her in a visible soft white cotton shirt as the primary outermost top. The shirt is warm off-white rather than stark synthetic white, with fine breathable cotton weave, gentle natural drape, soft wrinkles at elbow and waist, rolled sleeves, modest collar and small natural buttons. Keep a restrained faded vermilion cloth waist tie as a color accent, loosely over the shirt, not a stiff costume sash. The fabric should feel supple, comfortable, human and lived-in, with delicate bounced light and soft shadow transitions; no leather-like texture, no armor, no ornate embroidery, no new accessories or props. Keep one person only, fully visible from hair to shoes, no text. This is a costume revision, not a new character.
```

输入：`CH01-YOUNG-WOMAN-C001.png`，上传顺序仅此一张。工具：内置 image_gen；`transparent_background=false`；其他参数未知。

## C003 女角色腿部比例与 CH02 男角色，2026-12-02

用户认可 C002 女性服装，要求腿部比例拉长；另要求年轻男士、羊肚子手巾、紧实臂膀、高个、瘦长而有肌肉骨相的脸。各自独立出图，保留全部候选。女 C003 目检长腿效果明显，脸与服装基本连续；男 C001 的手巾两端像耳朵，故只作失败候选。男 C002 调整了手巾与姿势，脸部仍由用户审定。均未确认最终定装。

### 女 C003 准确提示词

```text
Edit the supplied full-body adult woman character card. Preserve this exact woman's face, warm satisfied expression, brown updo hairstyle, white soft cotton shirt with its natural weave and folds, faded red waist tie, dark trousers, cloth shoes, open-handed relaxed pose, warm-neutral studio background, lighting, and feature-animation rendering style. Proportion correction only: make her visibly taller and longer-legged, with a natural elegant adult leg-to-torso ratio. Lengthen both thighs and calves coherently from the hip downward by about 12–15%, keep both knees and ankles anatomically plausible and both feet fully visible, without stretching her head, neck, face, hands, shirt buttons, fabric texture or shoes. Maintain believable sturdy adult anatomy rather than fashion-illustration exaggeration. Reframe/extend the neutral studio canvas vertically as needed so hair and shoes remain fully inside the image, with adequate margin. One person, no text, no props, no environment.
```

输入顺序：女 C002 一张。

### 男 C001 准确提示词

```text
Use case: stylized-concept. Create a NEW independent full-body casting and costume master of ONE young adult man from a contemporary northern Chinese Loess Plateau village, age about 27–33. He is unusually tall, with long natural legs, broad but lean shoulders, a slim athletic build and visibly firm forearms; muscular definition is functional and restrained, not a bodybuilder. Face is elongated and narrow with defined cheekbones, firm jaw and subtle cheek/temple musculature, mature slim proportions, warm alert eyes, a relaxed fulfilled smile that reads satisfied and proud, not aggressive or childlike. On his head wear a culturally recognizable white cotton 羊肚子手巾 (Shaanbei-style yangduzi head towel): soft white cloth wrapped around the forehead and crown with the distinctive two short upright folded ends, clearly cloth not horns or a turban; textured, hand-folded, plausible attachment. Soft natural off-white cotton shirt with sleeves rolled to mid-forearm, leaving both firm forearms visible; indigo or dark-brown loose practical trousers, simple rural cloth shoes, restrained faded vermilion accent at waist. Clothing is contemporary folk-life workwear, tactile woven cotton, with relaxed natural wrinkles, not stage costume. Open hands visible, easy upright stance, full body from headcloth tips to shoes inside frame, warm-neutral seamless studio background, NO setting or props, no waist drum yet. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/CH01-YOUNG-WOMAN-C002-WHITE-SHIRT.png) is only the shared film-animation rendering, warm lighting, material softness and wardrobe family; this is a DISTINCT male identity with different face and tall body. Premium cinematic sculpted 3D feature-animation quality coherent with Xiaoman's world, human expressive features and subtle asymmetry. No extra people, no text, no drums or sticks, no exaggerated huge eyes, no generic superhero physique, no costume armor, no glossy fashion photo.
```

输入顺序：女 C002 一张，仅美术风格参考。

### 男 C002 准确提示词

```text
Edit this ONE young adult male full-body character card, keeping its tall height, long legs, firm athletic forearms, soft cream cotton shirt, dark loose trousers, shoes, warm-neutral background and premium cinematic 3D feature-animation materials. Correct three visible issues: (1) Replace the two upright fluffy bunny-ear-like ends of the white 羊肚子手巾 with a historically plausible soft white Shaanbei head towel wrapped across forehead and crown, its narrow cloth ends laid slightly back and down near the sides, visibly cloth with folded woven edges, absolutely no horns, ears, pom-poms or symmetrical spikes. (2) Refine the face to a distinct lean elongated adult male shape: narrower cheeks, longer lower face, defined but not square jaw, subtle cheekbone and jaw musculature, restrained content/proud closed-mouth smile; preserve brown eyes and warm human appeal. (3) Give him a different relaxed masculine stance from the woman: one hand resting lightly at his side and the other loosely touching the waist cloth, elbows not spread, whole body readable, hands visible. Keep the identity recognizable as this same man and the complete figure in frame. Do not add any drum, instruments, other person, text, or village background.
```

输入顺序：男 C001 一张。工具均为内置 image_gen，`transparent_background=false`，其他参数未知。

## 背心群众批次，2026-12-02

用户要求按现有美术设定做一批背心群众。以三名独立成年人为首批静态选角候选，人物不入景、道具未配置、无动画。CH03 与既有年轻女性的面部语汇偏近，群像采用前需并排检查身份辨识；CH04 脸型与身形差异明显；CH05 年龄、短发及橄榄背心提供另一个层次。三张均待用户选择，不标最终母版。参考图仅负责风格与材质，不继承身份。

### CH03 准确提交提示词

```text
Use case: stylized-concept. New independent character casting card, ONE adult female village crowd member, approximately 32 years old, clearly a different person from both reference characters. Full-body standing three-quarter view on a plain warm-neutral studio background, complete hair-to-shoes framing. She is a tall, strong but lean northern Chinese rural woman with a long oval face, defined cheekbones, sun-warmed skin, dark hair braided low. Easy proud, contented expression with a small natural smile. Filmic 3D feature-animation sculpting and tactile fabric consistent with reference image 1 (female C003) and reference image 2 (male C002), used ONLY for common rendering and wardrobe family; never copy their faces, pose, or exact clothes. Her costume: soft ivory cotton shirt with rolled sleeves, a dark indigo sleeveless woven cotton waistcoat/vest with visibly soft edges and slight wear, loose muted charcoal trousers, practical cloth shoes; a tiny subdued rust-red stitched edge rather than a big waist sash. Strong forearms visible, realistic adult proportions and long legs, hands relaxed at sides. No headscarf, no drum, no sticks or other props, no other people, no scene, no text, no ornate stage costume, no young-child proportions, no broad identical smile. Cinematic warm key and soft rim light, nuanced material and face quality.
```

输入顺序：女 C003、男 C002。

### CH04 准确提交提示词

```text
Use case: stylized-concept. New independent ONE-person full-body crowd casting card for the same Xiaoman-compatible cinematic 3D animated world. Male adult about 38, medium height and stocky but agile, entirely distinct from the tall lean headscarf man in reference image 1. Distinctive broad rectangular face, low straight eyebrows, slightly weathered sun-warmed complexion, cropped dark hair, rounder nose, clean shaven, a small satisfied grin and friendly laughing eyes; mature and human, not boyish. Costume is a sleeveless washed terracotta-brown woven cotton vest over a soft off-white long-sleeve shirt, forearms exposed by rolled cuffs, loose charcoal blue trousers, well-worn dark cloth shoes. A small repair patch on the vest and natural seams, no belt sash. Hands at sides, one hand lightly curled as if recently finished working, shoulders relaxed. Three-quarter front standing view, full body including both shoes and top of head on plain warm-neutral studio background, one person only. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/CH02-YOUNG-MAN-C002-HEADSCARF.png) is only for warm soft film lighting, tactile cloth and high-end sculpted animation quality; DO NOT copy his face, height, silhouette, white headscarf, sash, pose or outfit colors. No other person, no drum, no props, no text, no landscape, no flashy costume, no huge eyes, no glossy photorealism.
```

输入顺序：男 C002 一张。

### CH05 准确提交提示词

```text
Use case: stylized-concept. Make a NEW independent one-person full-body crowd character card for the same warm cinematic 3D feature-animation world. A northern Chinese rural woman about 46 years old, compact medium-height build with strong working arms, clearly distinct from the earlier young women: broader slightly square face, short dark hair streaked with a little gray tucked behind ears, calm eyes, fine lived-in smile lines, contented modest smile. Her posture is grounded and slightly turned toward camera, one hand resting at hip and the other naturally lowered, both hands visible. Costume: a soft olive-brown sleeveless woven cotton vest over a pale warm-white shirt with rolled sleeves, muted indigo straight trousers, practical dark cloth shoes; soft breathable textile, tactile stitching, natural wrinkles, an understated faded vermilion handkerchief tucked into one pocket rather than a sash. No hat, no headscarf, no jewelry, no drums or other props. Full body from head to shoes, plain warm-neutral studio background, one person only. Reference image 1 (C:/Users/76797/Desktop/chatgpt/cinematic-lab/projects/xiaoman-homecoming-song/v001/assets/chatgpt-v001/CH02-YOUNG-MAN-C002-HEADSCARF.png) is only for the common film-animation material, light and adult proportional realism; do not borrow his face, clothes, head cloth, tall stature or pose. Distinct face and silhouette from every other cast card. High quality sculpted feature-film facial expression, soft cinematic key and rim lighting. No extra people, no text, no landscape, no stereotyped festival costume, no tiny childlike eyes-or-head ratio, no model pose.
```

输入顺序：男 C002 一张。三图均用内置 image_gen；`transparent_background=false`；其它生成参数未知。

## 两位背心女性 C002，2026-12-02

用户要求这批女性群众的衬衫稍带红色、巴掌大的清瘦面部、清瘦手臂。CH03/CH05 各以对应 C001 为唯一编辑输入；男 CH04 未改。目检两图衬衫已转柔和砖红/豆沙红，脸颊与手臂收窄，背心及年龄区别保留。两张仍为独立人物静态候选，待用户定装；“巴掌大”为视觉比例描述，未作真实尺寸测量。

### CH03 C002 准确提交提示词

```text
Edit this existing full-body adult female village-crowd character, preserving her separate identity, low dark braid, age around 32, indigo sleeveless vest, trousers, shoes, calm satisfied expression, pose, warm-neutral background and cinematic Xiaoman-compatible 3D animation finish. Make the cotton shirt under her vest a soft muted warm red, like faded brick red or dusty madder, clearly visible at the sleeves, collar and hem; tactile breathable cotton with gentle folds, not saturated glossy crimson. Refine her facial structure to a smaller palm-sized narrow oval face with slimmer cheeks and delicate jaw, while keeping her recognizably the same adult woman, not a doll or child. Make both bare forearms and wrists visibly leaner and softer, remove prominent bulging muscle and veins, retain anatomically believable working-adult hands and arms. Keep the vest and its dark indigo color. No extra people, no new props or scenery, no text. Full figure including feet and hair remains in frame.
```

### CH05 C002 准确提交提示词

```text
Edit the supplied full-body midlife female village-crowd character, keeping her distinct approximately 46-year-old identity, short dark hair with a little gray, mature calm satisfied smile, olive-brown sleeveless vest, indigo trousers, shoes, one hand at hip pose, warm-neutral studio background and tactile cinematic 3D animated-film look. Change only the visible shirt under the vest from off-white to a muted soft warm red: dusty rose-madder cotton with gentle woven texture and relaxed folds at the collar, sleeves and hem, restrained rather than bright ceremonial crimson. Make her face a little smaller and more slender: narrower cheeks and a softly tapered jaw, while preserving her recognizable age, smile lines and distinct short-haired face. Make the forearms and wrists visibly slimmer and less muscular, with believable mature human anatomy and natural hands; do not make her adolescent or frail. Preserve the vest color, pocket accent, full-body framing and shoes. No extra people, no props, no environment, no text.
```

工具：内置 image_gen；`transparent_background=false`；其他参数未知。
