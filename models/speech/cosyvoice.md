# cosyvoice · Fun-CosyVoice3 FP16 和 S3TokenizerV3

先按[共用流程](../../common/README.md)设置 `ID=cosyvoice`，空库权重约 2.525 GiB。核对来源与许可后执行 fetch、verify。

[mlx-community/Fun-CosyVoice3-0.5B-2512-fp16](https://huggingface.co/mlx-community/Fun-CosyVoice3-0.5B-2512-fp16/tree/18ccb7fbd7246e8cd3420d02f5dd28595cc0fcd9) · [mlx-community/S3TokenizerV3](https://huggingface.co/mlx-community/S3TokenizerV3/tree/b143914b3e912278104824da706edc9c2d317c4e)

### CosyVoice3 本地 API

Apple Silicon。FP16 主模型与 S3TokenizerV3 必须分别校验，后者放在 speech_tokenizer 子目录。准备 Xcode 编译工具、CMake、Ninja 和可用的 Metal 工具链。参考[固定版本 Cookbook](https://github.com/sgl-project/sglang-omni/blob/a6e2fc6d98ab6abbed1c0ea40d0a7d6d038f3d74/docs/cookbook/fun_cosyvoice3.md)的 Native MLX 路径。先审阅构建脚本，再执行。

```bash
SRC="$WORK/src/sglang-omni"
checkout_model_source sgl-project/sglang-omni a6e2fc6d98ab6abbed1c0ea40d0a7d6d038f3d74 "$SRC"
cd "$SRC"
bash sglang_omni_mlx/native/scripts/build_runtime.sh "$WORK/runtime"
mkdir -p "$WORK/allowed-media"
"$WORK/runtime/bin/cosyvoice3_server" --model-path "$STORE/fun-cosyvoice3-fp16" \
  --model-name FunAudioLLM/Fun-CosyVoice3-0.5B-2512 --host 127.0.0.1 --port 8765 \
  --allowed-local-media-path "$WORK/allowed-media"
```

在第二终端验收。只做合成，不需要输入个人音色。

```bash
curl --noproxy '*' -fsS http://127.0.0.1:8765/health
curl --noproxy '*' --max-time 120 -fsS http://127.0.0.1:8765/v1/audio/speech \
  -H 'Content-Type: application/json' -d '{"input":"今天是晴天。","seed":1}' -o "$OUT/synthetic.wav"
python3.12 -B - "$OUT/synthetic.wav" <<'PY'
import sys, wave
with wave.open(sys.argv[1]) as f:
    assert f.getnframes() and any(f.readframes(f.getnframes()))
    print(f.getframerate(), f.getnchannels())
PY
```

复听并检查完整句。若 Metal 构建失败，核对编译工具与该固定版本的构建要求，记录失败，禁止复用其他机器的二进制。不要开放任意媒体目录或自动注册启动项。

## 机器清单

```json
{
  "purpose": "Fun-CosyVoice3 FP16 和 S3TokenizerV3",
  "platform": "macos-arm64",
  "ports": [
    8765
  ],
  "id": "cosyvoice",
  "sources": [
    {
      "repository": "mlx-community/Fun-CosyVoice3-0.5B-2512-fp16",
      "revision": "18ccb7fbd7246e8cd3420d02f5dd28595cc0fcd9",
      "provider": "hf",
      "folder": "fun-cosyvoice3-fp16",
      "files": [
        {"path":"config.json","remote":"config.json","bytes":1380,"sha256":"9cc01133150556729617139abb8da29515badce819930e35c7da11a88b595a03"},
        {"path":"model.safetensors","remote":"model.safetensors","bytes":1732403330,"sha256":"d7dc16402d2086e8b0996fe52462d9616e3eecd64f7cdb62f5c1acc898701374"},
        {"path":"tokenizer.json","remote":"tokenizer.json","bytes":10523354,"sha256":"5e3855f008ece7e02f09bad5c0aa492cd1594529a796b80193f4ef640200e58b"},
        {"path":"tokenizer_config.json","remote":"tokenizer_config.json","bytes":973,"sha256":"46a369aa40642d4be780e4842ea299e08764ff8edc64c2ad7738e04d94a51637"}
      ]
    },
    {
      "repository": "mlx-community/S3TokenizerV3",
      "revision": "b143914b3e912278104824da706edc9c2d317c4e",
      "provider": "hf",
      "folder": "fun-cosyvoice3-fp16/speech_tokenizer",
      "files": [
        {"path":"config.json","remote":"config.json","bytes":174,"sha256":"355c1cc1337107c89c786d7c2675d7a30322b204456f1a273acc037e291111cc"},
        {"path":"model.safetensors","remote":"model.safetensors","bytes":968059321,"sha256":"ee05a65d4472f089d55b5dfcd9e19f42e3245f4f19d612b90c04cb051a80105e"}
      ]
    }
  ]
}
```
