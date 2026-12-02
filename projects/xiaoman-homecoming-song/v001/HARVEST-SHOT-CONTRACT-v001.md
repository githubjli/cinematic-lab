# 丰收场两镜制作合同 v001

日期：2026-12-02。用途：小满家乡歌曲 MV 中的集体劳动插入段。用户认可大场子静帧方向，授权继续设计制作。当前以两条约 5.17 秒本地 H3 I2V 候选测试，正式成片时长与歌曲落点尚未锁定。没有付费外部视频调用。

## 上游与镜头逻辑

| 镜头 | 画面职责 | 第一帧 | 动作 | 声音 | 主要风险 |
| --- | --- | --- | --- | --- | --- |
| HV01-WIDE | 大场子建立众人劳动和麦粒/糠皮方向 | `assets/chatgpt-v001/KF-HARVEST-WIDE-C001.png` SHA-256 `1889D5F03B9735A1AD8DEDDEDAC151DA38E2457C49922A244DFF51291ABDACE7` | 男士一次小幅扬麦；众人轻微劳作；麦粒落向中央，糠皮向画面右侧 | 生成环境声仅参考，剪辑用用户原歌 | 群众增减、脸复制、手和木锨形变、粒子从空中再生 |
| HV02-MEDIUM | 同动作近一步看青年表情和分离 | `assets/chatgpt-v001/KF-HARVEST-MAN-MEDIUM-C001.png` SHA-256 `AD18BF3AB9103B38600D23E54F54D3BF9F1CF443326140D40BD50D6F5A92A899` | 双手握木锨，小幅扬麦，重麦粒回落、轻糠皮向右 | 同上 | 静帧参考 CH09，但动态可能换脸；木锨握持和麦粒重力 |

宽镜与中景静帧的服色、光线和扬麦方向大致相符；宽镜中心人未经身份锁定，尚不能认定与 CH09 完全同一角色。审片需先核对，若失败则用锁定的 CH09 与同一场景重建宽镜，不强行接剪。

## 实际提交

- 本地服务：本项目隔离 ComfyUI `127.0.0.1:8197`；共享 H3 权重只读。模板来源 `projects/comma-spring-field/v001/local-production-v001/workflows/SP02-I2V.api.json`，准确副本及输入哈希见 `local-production-v001/harvest-workflows/`。
- 模型链：MiniMax H3 FL2VA explicit first frame；1024×576、124帧、24fps、20 steps、`res_multistep`/`beta`，种子分别 `12020801`、`12020802`。实际输出和运行状态以本项目 `harvest-runs/` 为准。
- HV01 提交 ID：`0937e38f-6927-4ce7-b07d-1f71f6a9516c`；HV02 提交 ID：`17355a96-9258-487f-bb2b-3aceeb989008`。提交成功只表示入队，不表示生成或审片通过。

## 静帧准确提示词

### HV01-WIDE

```text
Cinematic 16:9 keyframe for a premium warm 3D animated film set in a contemporary north China Loess Plateau village, early-autumn harvest. A large open earthen threshing yard with 6 distinct adult villagers joyfully working together, different ages, faces, heights and muted cotton shirts/vests; natural happy expressions. Main action in clear center: one young man throws a small scoop of threshed WHEAT grain upward using a wooden winnowing shovel. Heavy golden wheat kernels fall near-vertically onto a clean pile; light pale chaff drifts horizontally to the right in the breeze. Two women gather grain, others carry woven baskets, all grounded with correct hands and tools. Wide slightly raised camera, full-body group, open yard, loess hills and modest plaster/stone houses beyond. Late-afternoon sunlight through a leafy tree catches the grain particles; warm ochre earth, soft red shirts, indigo and olive vests, natural dappled shadow. Tactile sculpted faces, believable wheat and wood, film-level lighting. No rice, no duplicated people, no carnival, no drums, no text, no giant floating wheat stalks.
```

### HV02-MEDIUM

```text
Create a cinematic 16:9 MEDIUM SHOT keyframe for the same early-autumn wheat harvest sequence, premium warm sculpted 3D animated-feature style. Reference image 1 is the exact IDENTITY and COSTUME of the young adult man CH09: preserve his slim long face, short black hair, warm expressive eyes, off-white soft shirt, dark indigo sleeveless vest and adult athletic build. Frame from about mid-thigh to above his head, at eye-level three-quarter angle. He has a lively but natural happy smile and is in the readable middle of a wheat WINNOWING action: both hands hold one broad wooden shovel, its blade angled upward from his left side; a modest amount of already-threshed golden WHEAT kernels has just risen into a sunlit arc and is beginning to fall close to him, while much lighter pale chaff drifts sideways to frame right. The heavy kernels and chaff must be clearly distinct in size, trajectory and weight; the shovel must connect anatomically to both hands. Background softly blurred but coherent with a rural loess threshing yard: rough stone wall, warm plaster houses, a leafy tree filtering late-afternoon sun, hints of a few working adults far behind but no duplicate of this man. Dappled light and glinting grain particles, ochre, muted red and indigo palette, tactile cloth/wood/wheat materials. Attractive through living expression and purposeful movement, not fashion advertising. No rice grains, no corn kernels, no huge wheat stalks floating, no drum, no extra limbs, no text.
```

## 动态审片门槛

逐帧或抽帧确认人物数量、脸、服色、双手木锨连接、麦粒与糠皮运动方向、脚/地面接触；再完整实时播放检查动作连续性。视频通过后才做音乐落点试剪；环境声若与歌曲冲突则静音。技术完成与视觉通过分别记。

## 2026-12-02 实际输出与初审

第一次大场景 image_gen 使用 BG02/BG08 两张参考提交，调用长时间未返回，主动终止；无可用输出，不能计为成功。随后使用无图参考的简化提示生成 `assets/chatgpt-v001/KF-HARVEST-WIDE-C001.png`，用户反馈“哇塞，不错”；中景使用 CH09 单图身份参考生成 `KF-HARVEST-MAN-MEDIUM-C001.png`。两张成功静帧的准确提示词见 `assets/chatgpt-v001/HARVEST-KEYFRAMES-PROMPTS-v001.md`；实际 H3 动作提示词、源图 SHA 与参数保存在本项目 `local-production-v001/harvest-workflows/`。

两条本地输出均 success，技术解码正常，各 124 帧、24fps、1024×576、约 5.167 秒：

| 镜头 | 输出 | SHA-256 | 抽帧观察 |
| --- | --- | --- | --- |
| HV01-WIDE | `local-production-v001/harvest-runs/HV01-WIDE/candidate.mp4` | `b83060a7b4484c24ef4d216b4a7e0b0cc492a5d5f1ee0fa2ff71ae674c0ed26e` | 1/3/5 秒六人位置大致稳定，木锨动作和落麦可读；麦堆增长过快，中间人物也被粒子遮挡，身份与手部需完整播放复核。 |
| HV02-MEDIUM | `local-production-v001/harvest-runs/HV02-MEDIUM/candidate.mp4` | `3c43fd319e59fe6c0a55b82238e0ef261ffc5412c462067ba78652007d690f17` | 1/3/5 秒双手与木锨基本相接，麦粒下落/糠皮右飘可读；脸比静态 CH09 更夸张，近景身份待审。 |

两镜顺切、弃生成环境声，叠用户源歌 35.0–45.33 秒**临时片段**，产出 `outputs/harvest-motion-v001/HARVEST-TWO-SHOT-MUSIC-PREVIEW-v001.mp4`，SHA-256 `df161621ce1932ae28c8103f97282694ed85eba176e7ef52617991b5162bca75`。技术检查为 10.333 秒、H.264 1024×576 24fps 与 AAC；9 秒抽帧正常。原曲 SHA-256 `58F8E8837C7033A07BC44611C1F7541BB2893A16DC5FE353BB76A3A891C7983E`。35 秒音源位置尚未核实是否最佳乐句或节拍；不是最终 MV 时间码。执行命令与 EDL 在 `local-production-v001/assemble-harvest.py` 和 `outputs/harvest-motion-v001/manifest.json`。

审查结论：**本地技术 S3 通过，视觉/表演/声音节拍未达到 S4**。用户需完整观看两镜顺切，导演选用待定。下轮优先检查宽镜男士与 CH09 是否同一身份、麦堆质量守恒、音画落点；必要时重生宽镜，保留本版做对照。
