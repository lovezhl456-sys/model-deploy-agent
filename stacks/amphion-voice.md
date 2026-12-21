# amphion-voice · AmphionLive 9B + ATD + Kokoro，含辅助识别

组合依赖为 amphion、atd、kokoro、sensevoice。先执行[共用装配流程](../common/mac-gateway.md)，进入其指定目录后再运行本卡。

### 建立 AmphionLive 双工网关

仅 Apple Silicon。组合使用 AmphionLive MLX 4bit、显式 8 位 ATD 文本层、Kokoro 和通用 SenseVoice，权重约 19.64 GiB。启动器省略参数时使用 16 位，与本卡不同。需同时预留三个端口。

```bash
cd "$MAC"
.venv/bin/python -B manage.py --amphion start --atd-bits 8
.venv/bin/python -B manage.py --amphion status
```

9300 提供 ATD，8796 是原生语音会话，8795 是工作台网关。使用 8795 试呼时不要占用 8796 的唯一会话。检查 `native`、`amphion`、`gated` 三个策略，依次为自主开口、旁路观察 ATD、首声门控。回到共用流程第 4 步。若原生服务未就绪，先查第二环境的 MLX、英文词典、Kokoro 和模型组件，不要直接拉起第二套服务。

仅停止本次启动的组合，在 `$MAC` 执行 `.venv/bin/python -B manage.py --amphion stop`。

## 机器清单

```json
{
  "purpose": "AmphionLive 9B + ATD + Kokoro，含辅助识别",
  "platform": "macos-arm64",
  "ports": [
    8795,
    8796,
    9300
  ],
  "id": "amphion-voice",
  "members": [
    "amphion",
    "atd",
    "kokoro",
    "sensevoice"
  ],
  "atd_bits": 8,
  "text_bits": 4,
  "engine": "AmphionLive/AmphionLive-1.0-9B-MLX-4bit",
  "policies": [
    "native",
    "amphion",
    "gated"
  ]
}
```
