# qwen-asr · Qwen3-ASR 0.6B MLX 8bit

先按[共用流程](../../common/README.md)设置 `ID=qwen-asr`，空库权重约 0.941 GiB。核对来源与许可后执行 fetch、verify。

[mlx-community/Qwen3-ASR-0.6B-8bit](https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-8bit/tree/89e96d92ba34aca20b3e29fb10cc284097d1219f)

### 本地转写

先执行 [MLX 环境](../../common/mlx.md)。这是 0.6B 的 8 位语音识别器，与 4B 文本指令模型分开部署。只需本地音频。WAV 为已知内容的单声道 16 kHz 测试语音，EXPECTED 为应包含的词。

```bash
"$PY" -B - "$STORE/Qwen3-ASR-0.6B-8bit" "$WAV" "${EXPECTED:?指定一个预期词}" <<'PY'
import sys
import numpy as np, soundfile as sf
from mlx_audio.stt.utils import load_model
x, rate = sf.read(sys.argv[2], dtype="float32")
assert x.ndim == 1 and rate == 16000 and len(x) >= 1600 and np.isfinite(x).all()
model = load_model(sys.argv[1])
text = model.generate(x, language=None, temperature=0.0, max_tokens=256).text.strip()
assert text and sys.argv[3] in text
print("matched", len(text))
PY
```

未命中时检查采样率、语言与词表，保留失败。禁止为试跑这个模型而启动会调用外部 LLM 的完整级联服务。

## 机器清单

```json
{
  "purpose": "Qwen3-ASR 0.6B MLX 8bit",
  "platform": "macos-arm64",
  "ports": [],
  "id": "qwen-asr",
  "sources": [
    {
      "repository": "mlx-community/Qwen3-ASR-0.6B-8bit",
      "revision": "89e96d92ba34aca20b3e29fb10cc284097d1219f",
      "provider": "hf",
      "folder": "Qwen3-ASR-0.6B-8bit",
      "files": [
        {"path":"README.md","remote":"README.md","bytes":1008,"sha256":"404c9125240861c9c8c23f2452e7140a9664d8393900b42bb0a411dc15abf79c"},
        {"path":"chat_template.json","remote":"chat_template.json","bytes":1161,"sha256":"75a8cfca24f00de72d796fbfed6858fc9614ef3dabd8696684cc3bc03a9c58ff"},
        {"path":"config.json","remote":"config.json","bytes":7187,"sha256":"5d104a945fed08728ab010f12bf3ce5ab4d0794bba276d81bff5bd83ae9d2be0"},
        {"path":"generation_config.json","remote":"generation_config.json","bytes":142,"sha256":"1da527824d81e07118facff437e03f2e24a23311e3bdeb2368973fe77e5f275c"},
        {"path":"merges.txt","remote":"merges.txt","bytes":1671853,"sha256":"8831e4f1a044471340f7c0a83d7bd71306a5b867e95fd870f74d0c5308a904d5"},
        {"path":"model.safetensors","remote":"model.safetensors","bytes":1006229426,"sha256":"b5bfe4abc1b4c6e58b633096682ec2b6297298add1527119936107d211adf0e8"},
        {"path":"model.safetensors.index.json","remote":"model.safetensors.index.json","bytes":71815,"sha256":"caa32ece76c395ba241533eb4aceb0efbc72488ef3d8d2fd3c677ce068dad57d"},
        {"path":"preprocessor_config.json","remote":"preprocessor_config.json","bytes":330,"sha256":"45e120a4eda2c20c5d7f2ea9354e63536bf35e27aa573fb7cdf78017b378770d"},
        {"path":"tokenizer_config.json","remote":"tokenizer_config.json","bytes":12487,"sha256":"4942d005604266809309cabc9f4e9cb89ce855d59b14681fdc0e1cc62ea26c4c"},
        {"path":"vocab.json","remote":"vocab.json","bytes":2776833,"sha256":"ca10d7e9fb3ed18575dd1e277a2579c16d108e32f27439684afa0e10b1440910"}
      ]
    }
  ]
}
```
