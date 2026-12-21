# sensevoice-yue · SenseVoice Small 粤语微调 int8

先按[共用流程](../../common/README.md)设置 `ID=sensevoice-yue`，空库权重约 0.221 GiB。核对来源与许可后执行 fetch、verify。

[csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2025-09-09](https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2025-09-09/tree/355f4d4884d8afd08aef04b9007a8556d7b463b2)

### 粤语离线识别

此版对齐 [WSYue-ASR 的粤语微调来源](https://huggingface.co/ASLP-lab/WSYue-ASR/tree/main/sensevoice_small_yue)。锁定目标是本机实际使用的 sherpa ONNX INT8 文件与词表，不下载同目录的 ORT、压缩包和测试录音。

```bash
export ASR_DIR="$STORE/SenseVoiceSmall-yue-int8"
```

执行 [ONNX 共用环境和识别用例](../../common/onnx.md)，用已知粤语短句验收。电话音频先在私有工作目录将 G.711 正确解码并转换为 16 kHz 单声道 PCM16 WAV。不要把压扩编码直接当 PCM。多语种对照另选[通用版](sensevoice.md)。

## 机器清单

```json
{
  "purpose": "SenseVoice Small 粤语微调 int8",
  "platform": "macos-arm64-or-linux",
  "ports": [],
  "id": "sensevoice-yue",
  "sources": [
    {
      "repository": "csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2025-09-09",
      "revision": "355f4d4884d8afd08aef04b9007a8556d7b463b2",
      "provider": "hf",
      "folder": "SenseVoiceSmall-yue-int8",
      "files": [
        {"path":"model.int8.onnx","remote":"model.int8.onnx","bytes":237115547,"sha256":"12ca1a2ae7ecf3e0019ef2822307ee0b5cadc9196569e379b4c4026f8205276d"},
        {"path":"tokens.txt","remote":"tokens.txt","bytes":315894,"sha256":"f449eb28dc567533d7fa59be34e2abca8784f771850c78a47fb731a31429a1dc"}
      ]
    }
  ]
}
```
