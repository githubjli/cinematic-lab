# 上传阶段恢复

2026-11-30。首轮CLI退出1，error.step=put_image，HTTP504，task_id=null。对应官方v0.2.42源码src/commands/tasks.rs先完成全部upload_prepared_image，再在约731行POST /vidu/v1/tasks；本次退出于前置图片PUT阶段，没有到视频任务POST。故不是生成任务未知结果，不增加生成样本；允许恢复前置上传，不删除原一次性守卫。

恢复使用单独命令resume-upload，验证原记录task_id空且step严格为put_image，保留upload-failure-v001.json，创建另一个独立防重复守卫。若后续POST/网络结果有歧义，停止重提并查历史；不以没有task_id普遍推断无任务。

来源：https://github.com/shengshu-ai/vidu-cli/blob/v0.2.42/src/commands/tasks.rs 。实际失败原响应仅runtime本地，避免签名链接/原始响应进Git。
