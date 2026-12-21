# atd · Fish ATD 话轮检测

先按[共用流程](../../common/README.md)设置 `ID=atd`，空库权重约 9.082 GiB。核对来源与许可后执行 fetch、verify。

[fishaudio/realtime1-mini-atd](https://huggingface.co/fishaudio/realtime1-mini-atd/tree/3fd38d6f911f669452215168e4f97811acee70f7)

### 独立话轮检测

这个公开路径使用 Linux CUDA 和 BF16。按[上游服务说明](https://github.com/fishaudio/fish-realtime/tree/062d240559d4446204c5b88ef2ceecc5de17580b/realtime/atd_server)核对 GPU 支持和显存。Apple Silicon 使用[定制装配](../../common/mac-gateway.md)的适配层，不能直接运行 CUDA 命令。ATD 只判断轮次，不生成答复。

```bash
FISH="$WORK/src/fish-realtime"
checkout_model_source fishaudio/fish-realtime 062d240559d4446204c5b88ef2ceecc5de17580b "$FISH"
ATD="$STORE/realtime1-mini-atd"
prepare_model_env -r "$ATD/requirements.txt" aiohttp
"$PY" -B -c 'import torch; assert torch.cuda.is_available() and torch.cuda.is_bf16_supported()'
cd "$FISH/realtime"
HF_HUB_OFFLINE=1 "$PY" -B -m atd_server.server --model "$ATD" --host 127.0.0.1 --port 9300 --max-sessions 1
```

在第二终端复用变量执行。核对 ok、decode 和 tick_ms=320。检查样例逐块有响应、语音开始及结束事件和会话释放。测试音频来自该上游固定版本。

```bash
cd "$FISH/realtime"
curl --noproxy '*' -fsS http://127.0.0.1:9300/health
"$PY" -B -m atd_server.check "$STORE/realtime1-mini-atd/examples/sample_multiturn.wav"
```

若已完成 Mac 配套导入且仅需 ATD，则只准备适配包的第一环境和本卡权重，使用 `$MAC/models`。在 `$MAC` 执行 `.venv/bin/python -B atd_mlx.py --bits 8 --port 9300`，复用上面的健康检查和示例，令 PY 指向第一环境。不要与组合实例争用 9300。结束时关闭自己的前台进程。

## 机器清单

```json
{
  "purpose": "Fish ATD 话轮检测",
  "platform": "cuda",
  "ports": [
    9300
  ],
  "id": "atd",
  "sources": [
    {
      "repository": "fishaudio/realtime1-mini-atd",
      "revision": "3fd38d6f911f669452215168e4f97811acee70f7",
      "provider": "hf",
      "folder": "realtime1-mini-atd",
      "files": [
        {"path":"LICENSE","remote":"LICENSE","bytes":19918,"sha256":"e0a52a9afc2f35ee342aca65b67d68f06164e7ce86da4d08bd763c28d3ddac29"},
        {"path":"NOTICE","remote":"NOTICE","bytes":3230,"sha256":"03d2cb21a862b12a1036ee974761661795cec813bb142f50bd2960ba312ee74a"},
        {"path":"README.md","remote":"README.md","bytes":8725,"sha256":"cfe934c28c9a2699badddab896c2a1508b29f15db82421358a4bd5c6e12ada81"},
        {"path":"SHA256SUMS","remote":"SHA256SUMS","bytes":2048,"sha256":"d7f75cb282875c566ba0ff8815e8e149d8aa6b7abe54b9e66d62df56482bcdab"},
        {"path":"audio_encoder_fish_atd.py","remote":"audio_encoder_fish_atd.py","bytes":18978,"sha256":"97f95042f65e61628924780d7c1d30c9066f78a85b1ef34aef7a7e49140efd81"},
        {"path":"audio_mel.py","remote":"audio_mel.py","bytes":11856,"sha256":"3148a46e6cb26d8b8853133ba3056f8d923d21f87d8fc929986d6ff1fedc1719"},
        {"path":"config.json","remote":"config.json","bytes":5300,"sha256":"b12197824f0c3e416b1a9ac87f03094b73baebe63bc1a2e39f8de1db0a397a79"},
        {"path":"configuration_fish_atd.py","remote":"configuration_fish_atd.py","bytes":10997,"sha256":"d28e3bbe3163f5d3d5e18928d815f05ae7a64ed21e6a21f3307d1b0eb95c8943"},
        {"path":"decode_chain.py","remote":"decode_chain.py","bytes":11030,"sha256":"26b78a8990e173579e00be7c61370380e808aede372646263a969df1f5afd1ed"},
        {"path":"examples/reference_chunks_multiturn_reset.jsonl","remote":"examples/reference_chunks_multiturn_reset.jsonl","bytes":92574,"sha256":"dc38762a65437df790747ba94a7ed3a305bc83dc457a88f4eb4183d77e424b82"},
        {"path":"examples/reference_chunks_preroll0.jsonl","remote":"examples/reference_chunks_preroll0.jsonl","bytes":22316,"sha256":"738c7fa0fd0f161746d03e74b262cd6d5513a37be1487d77e37fbc338c04dc3d"},
        {"path":"examples/reference_chunks_preroll4.jsonl","remote":"examples/reference_chunks_preroll4.jsonl","bytes":22325,"sha256":"ef25901a0113bec0b685d82f3390788c62ec27f7df183de0c62f56499715d56a"},
        {"path":"examples/sample_multiturn.wav","remote":"examples/sample_multiturn.wav","bytes":1104044,"sha256":"2f9ae8d7a530d5d41fd6276015809383a2415c405812fb9e5c23fd8410545914"},
        {"path":"examples/sample_speech.wav","remote":"examples/sample_speech.wav","bytes":274604,"sha256":"226cc47e9cf44e750dcb155f1362b9ed7dced60bb0bb19e44286988adbbb8ebb"},
        {"path":"mel_calibration.json","remote":"mel_calibration.json","bytes":230,"sha256":"542feac35e0097d1ad200d715d8b4bb8e6537ea1706d308a22a44501e4a10dd9"},
        {"path":"model-00001-of-00002.safetensors","remote":"model-00001-of-00002.safetensors","bytes":5355439768,"sha256":"df1789e5ce032198cb610253147c4fb11b588cb4847e2dc99f7eb8dab81282cb"},
        {"path":"model-00002-of-00002.safetensors","remote":"model-00002-of-00002.safetensors","bytes":4373662288,"sha256":"b154c0d7de87c9cba3b47443f1999dd137e5722abfe7260a1ded81fc7051305e"},
        {"path":"model.safetensors.index.json","remote":"model.safetensors.index.json","bytes":87514,"sha256":"10e1309b3119aa44315646fc9066e9cc2bcb0594230f3d502a46624694b712ab"},
        {"path":"modeling_fish_atd.py","remote":"modeling_fish_atd.py","bytes":21724,"sha256":"f7dcf9d030e632aca064502e8a5a1d38a4745b25bc3328855c32455a739259f7"},
        {"path":"quickstart.py","remote":"quickstart.py","bytes":14356,"sha256":"bbeb6cd3c1fb36082fb1f871ad45eb5c8fe739c75d9e20647ba96db9b0f312ba"},
        {"path":"requirements.txt","remote":"requirements.txt","bytes":237,"sha256":"35420d78b62666beb23c23d75b8d80774a9eec713bf88bf8e91832f3cfc7e09f"},
        {"path":"streaming_engine.py","remote":"streaming_engine.py","bytes":20842,"sha256":"ced1f27f5132ee7b7a19154f413a97c74ee5a303ac9170ce925e9f27e34e77a4"},
        {"path":"tokenizer.json","remote":"tokenizer.json","bytes":20863054,"sha256":"a4a05e95d9a9b1ade6d108dc001bf7fd191eea4421cbcdbd8c33bb9bce5fc125"},
        {"path":"tokenizer_config.json","remote":"tokenizer_config.json","bytes":171443,"sha256":"80b574bd9d458dcd59f4a08052ef49e5cd9462bbd042ea641aa3377bd5c1d2fd"}
      ]
    }
  ]
}
```
