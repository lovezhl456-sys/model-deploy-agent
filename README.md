# Model Deploy Agent

让具有终端权限的 Agent 把选定模型部署到另一台机器。每张模型卡都包含固定来源、安装与验收命令、失败处理和机器可读清单。仓库包含 15 个独立目标和 3 套组合，不包含权重、录音、运行日志、私有网关或凭据。

## 从这里交给 Agent

```text
请先读 AGENTS.md，列出目标设备与所选模型的兼容性、缺件和增量空间。
目标为 fish-voice。先给计划，不下载、不启动、不停止其他服务。
如果缺定制适配包，说明独立 Thinker 能做到哪一步，等我决定是否改目标。
```

要直接部署时，把目标和允许执行的阶段写进任务。例如“部署 silero，允许下载该固定版本并做本机离线验收”。也可执行只读命令获取目标编号、文件体积和卡片位置。

```bash
python3.12 -B -m common list
python3.12 -B -m common guide fish-voice
```

## 按任务选一份

| 目标 | 部署卡 |
|---|---|
| Apple Silicon 定制网关，另需私有适配包 | [Fish Thinker + ATD](stacks/fish-voice.md) · [AmphionLive + ATD](stacks/amphion-voice.md) · [MOSS 按轮理解](stacks/moss-turn.md) |
| 独立实时与音频理解 | [Fish Thinker](models/realtime/thinker.md) · [Fish ATD](models/realtime/atd.md) · [AmphionLive](models/realtime/amphion.md) · [MOSS Audio](models/realtime/moss.md) |
| 合成 | [Kokoro](models/speech/kokoro.md) · [CosyVoice3 和 S3TokenizerV3](models/speech/cosyvoice.md) |
| 识别 | [Qwen3-ASR](models/speech/qwen-asr.md) · [SenseVoice 通用](models/speech/sensevoice.md) · [SenseVoice 粤语](models/speech/sensevoice-yue.md) |
| 文本和向量 | [Qwen3 4B](models/text/qwen-chat.md) · [Qwen3 Embedding](models/text/qwen-embed.md) · [BGE 中文](models/text/bge-zh.md) |
| 语音分析 | [Smart Turn](models/analysis/smart-turn.md) · [Silero VAD](models/analysis/silero.md) · [ViSQOL](models/analysis/visqol.md) |

[共用流程](common/README.md)包括权限、磁盘、下载校验、隔离环境和终止条件。[来源与适用范围](SOURCES.md)记录已经核验的层次和上游要求。[发布检查](SECURITY.md)说明允许进入 Git 的材料。

独立模型使用公开上游。定制组合依赖自行持有的适配包，先核对摘要再准备权重。仅用这个仓库不能复建定制 8795 网关。没有运行工具的聊天模型只能给计划或解读已提供的证据。
