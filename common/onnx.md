# CPU 推理共用环境

完成权重检查后在同一会话中按目标选择一组。仅在新环境安装。这里的版本来自参考环境，目标机器无适用 wheel 时停止并记录差异。

```bash
case "$ID" in
  sensevoice|sensevoice-yue) prepare_model_env sherpa-onnx==1.13.8 numpy==2.5.5 ;;
  bge-zh) prepare_model_env onnxruntime==1.32.0 numpy==2.5.5 tokenizers==0.23.3 ;;
  smart-turn) prepare_model_env onnxruntime==1.32.0 numpy==2.5.5 transformers==5.27.1 ;;
  silero) prepare_model_env onnxruntime==1.32.0 numpy==2.5.5 ;;
  *) exit 2 ;;
esac
```

识别模型共用以下验证。卡片给出 `ASR_DIR`。使用与语言匹配、已获授权且内容已知的短 WAV。非空只证明识别链路可用，还要本地核对一个预期词；不要输出完整转写。

```bash
"$PY" -B - "$ASR_DIR" "$WAV" <<'PY'
import sys, wave
from pathlib import Path
import numpy as np
import sherpa_onnx as so
root = Path(sys.argv[1])
with wave.open(sys.argv[2]) as f:
    assert (f.getframerate(), f.getnchannels(), f.getsampwidth()) == (16000, 1, 2)
    x = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").astype("float32") / 32768
engine = so.OfflineRecognizer.from_sense_voice(model=str(root / "model.int8.onnx"),
    tokens=str(root / "tokens.txt"), provider="cpu", language="auto", use_itn=True, num_threads=1)
stream = engine.create_stream()
stream.accept_waveform(16000, x)
engine.decode_stream(stream)
text = stream.result.text.strip()
assert text
print("decoded_chars", len(text))
PY
```
