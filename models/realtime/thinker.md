# thinker · Fish 35B-A3B Q4_K_M 和 Q8_0 音频投影，输出为文本

先按[共用流程](../../common/README.md)设置 `ID=thinker`，空库权重约 19.799 GiB。核对来源与许可后执行 fetch、verify。

[ggml-org/Realtime1-Mini-Thinker-GGUF](https://huggingface.co/ggml-org/Realtime1-Mini-Thinker-GGUF/tree/06902aba731361f593257b4497de1952aa096f28)

### 交付目标

只启动音频输入、文字输出的原生 Thinker。完整语音对话需改选 [fish-voice](../../stacks/fish-voice.md)。先按[共享构建](../../common/llama.md)生成 LLAMA。使用 35B-A3B 对应的主权重和配套投影，缺一即停。以下以 Metal 环境为例，CPU 分支仅作兼容验证。

```bash
DIR="$STORE/Realtime1-Mini-Thinker-GGUF"
GPU=(-ngl 0)
if [[ "$(uname -sm)" = "Darwin arm64" ]]; then GPU=(-ngl all --n-cpu-moe 8); fi
"$LLAMA" -m "$DIR/Realtime1-Mini-Thinker-Q4_K_M.gguf" \
  --mmproj "$DIR/mmproj-Realtime1-Mini-Thinker-Q8_0.gguf" \
  --alias fishaudio/realtime1-mini-thinker --ctx-size 8192 --parallel 1 \
  --host 127.0.0.1 --port 18895 --no-ui --reasoning off "${GPU[@]}"
```

另一终端先查 `curl --noproxy '*' -fsS http://127.0.0.1:18895/health`。再以 16 kHz 单声道 PCM16 WAV 试一次原生 WebSocket。使用装有 aiohttp 的独立环境。这里不经过 8795，不会产生 TTS。

```bash
prepare_model_env aiohttp==3.14.5
"$PY" -B - "$WAV" <<'PY'
import asyncio, base64, sys, wave
import aiohttp
async def test():
    with wave.open(sys.argv[1]) as f:
        assert (f.getframerate(), f.getnchannels(), f.getsampwidth()) == (16000, 1, 2)
        async with aiohttp.ClientSession(trust_env=False) as http:
            async with http.ws_connect("ws://127.0.0.1:18895/v1/realtime") as ws:
                assert (await ws.receive_json())["type"] == "session.created"
                fmt = {"type": "audio/pcm", "rate": 16000}
                await ws.send_json({"type":"session.update","session":{"type":"realtime",
                    "output_modalities":["text"],"audio":{"input":{"format":fmt}}}})
                assert (await ws.receive_json())["type"] == "session.updated"
                while chunk := f.readframes(320):
                    await ws.send_json({"type":"input_audio_buffer.append",
                                        "audio":base64.b64encode(chunk).decode()})
                    await asyncio.sleep(0.02)
                await ws.send_json({"type":"response.create"})
                nchars = 0
                while True:
                    event = await ws.receive_json()
                    assert event["type"] != "error"
                    if event["type"] == "response.output_text.delta":
                        nchars += len(event["delta"].strip())
                    if event["type"] == "response.done":
                        assert event["response"]["status"] == "completed" and nchars
                        print("text_chars", nchars)
                        return
asyncio.run(asyncio.wait_for(test(), 120))
PY
```

只看到端口监听算未验收。缺少音频事件时核对 llama.cpp 提交、mmproj 以及输入格式。需复核语义时仅在当地查看合成问题的答案。按共用流程关闭本次测试进程。

## 机器清单

```json
{
  "purpose": "Fish 35B-A3B Q4_K_M 和 Q8_0 音频投影，输出为文本",
  "platform": "macos-arm64-or-linux",
  "ports": [
    18895
  ],
  "id": "thinker",
  "sources": [
    {
      "repository": "ggml-org/Realtime1-Mini-Thinker-GGUF",
      "revision": "06902aba731361f593257b4497de1952aa096f28",
      "provider": "hf",
      "folder": "Realtime1-Mini-Thinker-GGUF",
      "files": [
        {"path":".src_sha","remote":".src_sha","bytes":49,"sha256":"7367b28f6d14f1db622b5202aea334ee1084b5f9fa427548ca7b6588773abfc1"},
        {"path":"README.md","remote":"README.md","bytes":1468,"sha256":"a7de400bc05592266d9c6e22eec6631c37d7b3b85bb969496b1020325fec8761"},
        {"path":"Realtime1-Mini-Thinker-Q4_K_M.gguf","remote":"Realtime1-Mini-Thinker-Q4_K_M.gguf","bytes":20556053376,"sha256":"4290ee0e81d94d2d62c89cede114da99d5d422ae9712ad3da20236a03dde6784"},
        {"path":"mmproj-Realtime1-Mini-Thinker-Q8_0.gguf","remote":"mmproj-Realtime1-Mini-Thinker-Q8_0.gguf","bytes":703147168,"sha256":"178e689d1c161ab8f84b721759655af03d58a98b1802d08d43a8758550e4a76c"}
      ]
    }
  ]
}
```
