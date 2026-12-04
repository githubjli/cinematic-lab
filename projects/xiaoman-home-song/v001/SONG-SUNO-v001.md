# 《回家啦》歌词与 Suno 提交稿 v001

状态：**待用户审看；未提交 Suno，未生成音频。** 词为本项目新写。目标约 60 秒，以实际生成时长为准。

## 歌词（可直接粘贴）

```text
[Intro]
（轻腰鼓，两拍后进人声）

[Verse]
风把山路吹得暖
我把归期往前赶
巷口有人练腰鼓
窗里那盏灯还亮

[Pre-Chorus]
红绸才挂到一半
年还没到，心先满

[Chorus]
回家啦，回家啦
跟着鼓声走回家
回家啦，回家啦
妈，我比年先到家

[Outro]
门一开，风也停啦
妈，我回来啦
```

唱词意图：前四句从远路到家灯；预副歌点明“有年味、尚未过年”；副歌四句短、重复、可跟唱；结尾只让母女关系落地。逗号可出画面、不安排猫声抢唱。群众只在副歌末尾轻声应和“回家啦”，不唱成大型合唱。

## 风格提示词（Suno Style of Music）

```text
A concise 55–65 second Mandarin Chinese homecoming folk-pop song, 4/4 around 104 BPM. Warm, catchy, singable two-part hook repeating “回家啦”. Clear young adult female lead vocal, intimate and natural, with a tiny neighborhood response only on the final hook. Loess Plateau / northern Shaanxi folk color used lightly: dry hand waist-drum taps, a short airy suona-like ornament between phrases, acoustic guitar, warm bass, soft claps. Starts with two bars of road ambience and light drum, lifts into an open bright chorus, ends gently at the doorway. Festive anticipation before Lunar New Year, not New Year's Day: hopeful, playful, affectionate, modest scale. Clean modern production, crisp consonants, no long instrumental break, no extra verse, complete ending within about one minute.
```

## 排除词（如界面提供排除栏；否则并入风格提示末尾）

```text
No male lead, no elderly lead, no huge choir, no booming ceremonial drum solo, no shrill sustained suona, no EDM drop, no stadium anthem, no firecrackers, no spoken narration, no English lyrics, no extra repeated chorus, no long intro or outro, no abrupt cutoff.
```

## 提交与筛选规则

1. 用自定义歌词输入上述唱词；保留段落标签，删除 Intro 括号说明若模型把它唱出来。风格提示单独放音乐描述栏。
2. 先生成少量候选，再选**女声是否像小满、中文咬字清楚、副歌是否一听记住、年味是否克制、时长是否接近60秒**；不以成功返回代替试听通过。
3. 若候选超长，优先删多余重复段和冗长过门；若过短，再给副歌末行一次轻重复。不要靠视频变速硬凑60秒。
4. 选曲后记录实际提交原文、设置、任务ID、输出哈希与许可状态；画面根据真实音频做拍点表和口型分段。未经用户授权不提交付费生成或公开发布。
