# fish-voice · Fish Thinker + ATD + Kokoro，含辅助识别

组合依赖为 thinker、atd、kokoro、sensevoice。先执行[共用装配流程](../common/mac-gateway.md)，进入其指定目录后再运行本卡。

### 建立带音频的 Fish 网关

仅 Apple Silicon。本组合使用 8 位 ATD 文本层、原音频层、Thinker Q4_K_M、Q8_0 投影、Kokoro 和通用 SenseVoice。权重约 29.46 GiB。源码打补丁时以 llama.cpp 的独立构建副本为目标。不要改用未打补丁的 llama-server 替换私有套接字后端。

```bash
cd "$MAC"
bash build-thinker.sh
test -x .cache/thinker/metal/bin/llama-server
export FISH_ATD_RESIDENT=on
.venv/bin/python -B manage.py start --atd-bits 8
.venv/bin/python -B manage.py status
```

要求 9300 ATD、私有 `run/thinker/infer.sock` 和 8795 网关就绪；本组合不启动 8796。默认单路、上下文 8192、8 层 MoE 专家使用 CPU。策略 `fish` 提前起草，`fish_end` 等话轮结束再生成。回到共用流程第 4 步验收。异常时先区分投影缺失、Metal 构建和语音合成环境故障。

仅停止本次启动的组合，在 `$MAC` 执行 `.venv/bin/python -B manage.py stop`。

## 机器清单

```json
{
  "purpose": "Fish Thinker + ATD + Kokoro，含辅助识别",
  "platform": "macos-arm64",
  "ports": [
    8795,
    9300
  ],
  "id": "fish-voice",
  "members": [
    "thinker",
    "atd",
    "kokoro",
    "sensevoice"
  ],
  "atd_bits": 8,
  "text_bits": 4,
  "engine": "fishaudio/realtime1-mini-thinker",
  "policies": [
    "fish",
    "fish_end"
  ]
}
```
