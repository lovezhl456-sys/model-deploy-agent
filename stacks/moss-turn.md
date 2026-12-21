# moss-turn · MOSS 按轮理解 + ATD + 系统合成

组合依赖为 moss、atd。先执行[共用装配流程](../common/mac-gateway.md)，进入其指定目录后再运行本卡。

### 建立按轮音频理解网关

仅 Apple Silicon，权重约 18.82 GiB。MOSS 等话轮结束后理解整段音频，Fish ATD 控制话轮，macOS 系统音色输出语音。即使 WebSocket 持续连接，也不可标为流式语音推理或自然双工。

```bash
cd "$MAC"
say -v '?' | grep Tingting
.venv/bin/python -B manage_moss.py start --atd-bits 16 --moss-bits 8
.venv/bin/python -B manage_moss.py status
```

检查 9300 的检测事件与 8795 的 MOSS 模型身份，按共用流程第 4 步完成单轮试呼。模型在磁盘是原始分片，8 位指加载时的文本层。缺中文音色或处理器时先恢复依赖，不能自动换成云端合成。

仅停止本次启动的组合，在 `$MAC` 执行 `.venv/bin/python -B manage_moss.py stop`。

## 机器清单

```json
{
  "purpose": "MOSS 按轮理解 + ATD + 系统合成",
  "platform": "macos-arm64",
  "ports": [
    8795,
    9300
  ],
  "id": "moss-turn",
  "members": [
    "moss",
    "atd"
  ],
  "atd_bits": 16,
  "text_bits": 8,
  "engine": "OpenMOSS-Team/MOSS-Audio-4B-Thinking",
  "policies": []
}
```
