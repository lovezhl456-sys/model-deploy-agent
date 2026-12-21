# sensevoice · SenseVoice Small 多语种 int8

先按[共用流程](../../common/README.md)设置 `ID=sensevoice`，空库权重约 0.223 GiB。核对来源与许可后执行 fetch、verify。

[csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17](https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/tree/2365baeacb507f821a0c8120fcee3d484dba7a07)

### 多语种离线识别

选择与模型配套的 model.int8.onnx 和 tokens.txt。此版是通用识别器，也是定制网关的辅助读音路径。它与[粤语微调版](sensevoice-yue.md)文件名相同，不能在同一目录互换。

```bash
export ASR_DIR="$STORE/SenseVoiceSmall-int8"
```

执行 [ONNX 共用环境和识别用例](../../common/onnx.md)。验收至少一段已知普通话短句，跨语言场景再增加对应语种录音。用例通过只能说明这段音频的识别路径可用，不能证明业务字段已正确办理。

## 机器清单

```json
{
  "purpose": "SenseVoice Small 多语种 int8",
  "platform": "macos-arm64-or-linux",
  "ports": [],
  "id": "sensevoice",
  "sources": [
    {
      "repository": "csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17",
      "revision": "2365baeacb507f821a0c8120fcee3d484dba7a07",
      "provider": "hf",
      "folder": "SenseVoiceSmall-int8",
      "files": [
        {"path":"model.int8.onnx","remote":"model.int8.onnx","bytes":239233841,"sha256":"c71f0ce00bec95b07744e116345e33d8cbbe08cef896382cf907bf4b51a2cd51"},
        {"path":"tokens.txt","remote":"tokens.txt","bytes":315894,"sha256":"f449eb28dc567533d7fa59be34e2abca8784f771850c78a47fb731a31429a1dc"}
      ]
    }
  ]
}
```
