# 音频参数核对记录

2026-11-30，任务3574781845097682。提交和报价均显式包含`--with-audio`，run.json保留不含秘密的准确参数；任务详情input.with_audio/settings.with_audio却回显false。此为实际观测差异，不能直接认定最终无声或断言根因。

已只读检查官方CLI对应v0.2.42标签源码：
- [main.rs](https://github.com/shengshu-ai/vidu-cli/blob/v0.2.42/src/main.rs)：AudioOutputOptions声明default_missing_value为true，裸`--with-audio`按设计开启。
- [tasks.rs](https://github.com/shengshu-ai/vidu-cli/blob/v0.2.42/src/commands/tasks.rs)：build_task_body中将显式with_audio同时写入input和settings。

上述源码不是本次HTTP线缆抓包，不能代替实际服务端接收证据。可能涉及回显/服务端归一化/能力开关等，均未证实。先下载同一条任务的原文件，用FFprobe及实际听审核对；不修改已有CLI、不绕过SDK、不盲目重投。

服务端仍保留1个text和6个image输入。提示词差异检查显示正文无截断，服务端将换行保存为CRLF、台词两端弯引号转为反引号；准确回显原文单独保存在server-prompt.txt，差异见prompt-comparison.json。

结果更新：原MP4含1条非静音音轨，均值-34.0dB、峰值-4.8dB。回显false与实际含声并存，根因仍未知；不依据该字段判定音画功能失败。具体台词/声线/同步未听审，不等同声音通过。
