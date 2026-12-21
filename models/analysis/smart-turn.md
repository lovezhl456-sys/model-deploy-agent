# smart-turn · Smart Turn v3.2 CPU 句末预测

先按[共用流程](../../common/README.md)设置 `ID=smart-turn`，空库权重约 0.008 GiB。核对来源与许可后执行 fetch、verify。

[pipecat-ai/smart-turn-v3](https://huggingface.co/pipecat-ai/smart-turn-v3/tree/f766f81d3cfdf7737ac64aad813d91bbfd56bf93)

### 句末概率

执行 [ONNX 共用环境](../../common/onnx.md)。模型仓库和代码仓库分别固定版本。上游 inference.py 默认指向 v3.1，本卡直接使用 v3.2 文件，避免依赖旧文件名或本机未提交补丁。

```bash
"$PY" -B - "$STORE/smart-turn-v3/smart-turn-v3.2-cpu.onnx" <<'PY'
import sys
import numpy as np, onnxruntime as ort
from transformers import WhisperFeatureExtractor
f = WhisperFeatureExtractor(chunk_length=8)
x = f(np.zeros(128000,dtype=np.float32), sampling_rate=16000, max_length=128000,
      truncation=True, do_normalize=True, padding="max_length", return_tensors="np").input_features
s = ort.InferenceSession(sys.argv[1], providers=["CPUExecutionProvider"])
p = float(np.asarray(s.run(None, {"input_features":x})[0]).reshape(-1)[0])
assert 0 <= p <= 1
print("probability", p)
PY
```

零输入只证明能运行。按[参考推理](https://github.com/pipecat-ai/smart-turn/blob/4786657e242dfe77dd138699ac564ee074a2a543/inference.py)用同一说话人的未完句和完整句检验，截取最近 8 秒、短片左补零。报告两组概率，不拿 VAD 的人声存在性代替句末预测。

若 macOS 在导入特征提取依赖时出现 Xbyak_aarch64 原生错误，先核对解释器架构和隔离策略。有宿主执行许可后再用相同的零输入试一次，记录两次结果，不要因此修改模型或关闭系统防护。

## 机器清单

```json
{
  "purpose": "Smart Turn v3.2 CPU 句末预测",
  "platform": "macos-arm64-or-linux",
  "ports": [],
  "id": "smart-turn",
  "sources": [
    {
      "repository": "pipecat-ai/smart-turn-v3",
      "revision": "f766f81d3cfdf7737ac64aad813d91bbfd56bf93",
      "provider": "hf",
      "folder": "smart-turn-v3",
      "files": [
        {"path":"smart-turn-v3.2-cpu.onnx","remote":"smart-turn-v3.2-cpu.onnx","bytes":8679182,"sha256":"2bb026316b14a660486a75b1733cd3fbab8c2fd0314dc9af7be49f8cca967e4f"}
      ]
    }
  ]
}
```
