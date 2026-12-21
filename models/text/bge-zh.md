# bge-zh · BGE small zh v1.5 ONNX INT8

先按[共用流程](../../common/README.md)设置 `ID=bge-zh`，空库权重约 0.023 GiB。核对来源与许可后执行 fetch、verify。

[Xenova/bge-small-zh-v1.5](https://huggingface.co/Xenova/bge-small-zh-v1.5/tree/75c43b069aac4d136ba6bc1122f995fedcfd2781)

### 中文检索编码

按 [ONNX 共用环境](../../common/onnx.md)安装。本地文件名 model.onnx 对应锁内的 onnx/model_quantized.onnx。不要从同仓库任选同名模型。下面按模型输入名供值，提取 CLS 并归一化。

```bash
"$PY" -B - "$STORE/bge-small-zh-v1.5" <<'PY'
from pathlib import Path
import sys
import numpy as np, onnxruntime as ort
from tokenizers import Tokenizer
root = Path(sys.argv[1])
t = Tokenizer.from_file(str(root / "tokenizer.json"))
engine = ort.InferenceSession(str(root / "model.onnx"), providers=["CPUExecutionProvider"])
sample = t.encode("服务运行正常")
fields = {"input_ids":sample.ids, "attention_mask":sample.attention_mask,
          "token_type_ids":sample.type_ids}
feed = {p.name:np.asarray([fields[p.name]], dtype=np.int64) for p in engine.get_inputs()}
v = engine.run(None, feed)[0][0,0]
assert v.shape == (512,) and np.isfinite(v).all() and np.linalg.norm(v) > 0
v = v / np.linalg.norm(v)
print(v.size, float(np.linalg.norm(v)))
PY
```

应获得 512 维单位向量。迁移语料时在旧索引旁独立生成新索引，核对查询提示、文档分块、维度和召回样例。不要直接对旧 Qwen 索引写入 BGE 向量。

## 机器清单

```json
{
  "purpose": "BGE small zh v1.5 ONNX INT8",
  "platform": "macos-arm64-or-linux",
  "ports": [],
  "id": "bge-zh",
  "sources": [
    {
      "repository": "Xenova/bge-small-zh-v1.5",
      "revision": "75c43b069aac4d136ba6bc1122f995fedcfd2781",
      "provider": "hf",
      "folder": "bge-small-zh-v1.5",
      "files": [
        {"path":"model.onnx","remote":"onnx/model_quantized.onnx","bytes":24010842,"sha256":"15b717c382bcb518ba457b93ea6850ede7f4f1cd8937454aa06972366cd19bcc"},
        {"path":"tokenizer.json","remote":"tokenizer.json","bytes":439125,"sha256":"48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26"}
      ]
    }
  ]
}
```
