# silero · Silero VAD v6.2.2 ONNX 有声区间

先按[共用流程](../../common/README.md)设置 `ID=silero`，空库权重约 0.002 GiB。核对来源与许可后执行 fetch、verify。

[snakers4/silero-vad](https://github.com/snakers4/silero-vad/tree/60b7ffa243625ebdc1070275a29f18c87843786a)

### 流式人声概率

执行 [ONNX 共用环境](../../common/onnx.md)。本卡固定 Silero VAD v6.2.2。下例按 16 kHz，使用 512 个新采样、64 个历史采样和独立状态。

```bash
"$PY" -B - "$STORE/silero-vad/silero_vad.onnx" <<'PY'
import sys
import numpy as np, onnxruntime as ort
s = ort.InferenceSession(sys.argv[1], providers=["CPUExecutionProvider"])
state = np.zeros((2,1,128), np.float32)
for _ in range(3):
    y,state = s.run(None, {"input":np.zeros((1,576),np.float32), "state":state,
                            "sr":np.array(16000,dtype=np.int64)})
    assert state.shape==(2,1,128) and np.isfinite(state).all() and 0<=y.item()<=1
print("frames",3)
PY
```

真实流应滚动更新 64 个历史采样。每条录音、声道或会话重置状态。若目标是端到端检测，另验一段含语音与静音的标注音频，检查发声区间与边界。空输入成功不足以证明检测质量。

## 机器清单

```json
{
  "purpose": "Silero VAD v6.2.2 ONNX 有声区间",
  "platform": "macos-arm64-or-linux",
  "ports": [],
  "id": "silero",
  "sources": [
    {
      "repository": "snakers4/silero-vad",
      "revision": "60b7ffa243625ebdc1070275a29f18c87843786a",
      "provider": "github",
      "folder": "silero-vad",
      "files": [
        {"path":"silero_vad.onnx","remote":"src/silero_vad/data/silero_vad.onnx","bytes":2327524,"sha256":"1a153a22f4509e292a94e67d6f9b85e8deb25b4988682b7e174c65279d8788e3"}
      ]
    }
  ]
}
```
