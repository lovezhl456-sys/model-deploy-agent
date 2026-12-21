# moss · MOSS Audio 4B Thinking，整段音频理解

先按[共用流程](../../common/README.md)设置 `ID=moss`，空库权重约 9.733 GiB。核对来源与许可后执行 fetch、verify。

[OpenMOSS-Team/MOSS-Audio-4B-Thinking](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Thinking/tree/5163125c56c9d66eb3887221ef28e4ee506d59ef)

### 整段音频描述

独立参考路径按 Linux CUDA 准备，与 [MOSS 按轮网关](../../stacks/moss-turn.md)分开。核对[上游推理实现](https://github.com/OpenMOSS/MOSS-Audio/tree/66326e6e0db34f036c86a76ba005efa4830c69dd)和模型目录的自定义代码，尤其是 infer.py 的 trust_remote_code。仅在受信的隔离环境执行。

```bash
SRC="$WORK/src/MOSS-Audio"
checkout_model_source OpenMOSS/MOSS-Audio 66326e6e0db34f036c86a76ba005efa4830c69dd "$SRC"
cd "$SRC"
prepare_model_env --extra-index-url https://download.pytorch.org/whl/cu128 -e '.[torch-runtime]'
"$PY" -B -c 'import torch; assert torch.cuda.is_available()'
mkdir -p weights
test -s test/test_kr.mp3
test ! -e weights/MOSS-Audio-4B-Thinking
ln -s "$STORE/MOSS-Audio-4B-Thinking" weights/MOSS-Audio-4B-Thinking
HF_HUB_OFFLINE=1 "$PY" -B infer.py
```

只在全新副本建立链接。遇到同名文件先核对目标，不能强行覆盖。参考示例使用仓库自带的音频。完成条件是音频成功解码、模型加载、输出非空且描述与音频相符。退出后释放进程。没有实时流式模式或 ATD 的推断结论。

## 机器清单

```json
{
  "purpose": "MOSS Audio 4B Thinking，整段音频理解",
  "platform": "cuda",
  "ports": [],
  "id": "moss",
  "sources": [
    {
      "repository": "OpenMOSS-Team/MOSS-Audio-4B-Thinking",
      "revision": "5163125c56c9d66eb3887221ef28e4ee506d59ef",
      "provider": "hf",
      "folder": "MOSS-Audio-4B-Thinking",
      "files": [
        {"path":"README.md","remote":"README.md","bytes":23729,"sha256":"63f8bd202882d9f0574a82faf17e24a09cc728665909cead2606cc9ee56e2b5e"},
        {"path":"added_tokens.json","remote":"added_tokens.json","bytes":707,"sha256":"c0284b582e14987fbd3d5a2cb2bd139084371ed9acbae488829a1c900833c680"},
        {"path":"chat_template.jinja","remote":"chat_template.jinja","bytes":4116,"sha256":"87a2728cb8dc9fe424d624542f6060ec05a1d285ebbec578bb078900e33396b5"},
        {"path":"config.json","remote":"config.json","bytes":2714,"sha256":"e528a941446f4443f1b9fede12ea484e58a79d494c28d21ef1e73b5148abfbfa"},
        {"path":"configuration_moss_audio.py","remote":"configuration_moss_audio.py","bytes":1014,"sha256":"83c70f46e9e5aa9a2e48074e69b92768b236aa2f183f8b29aeb7f8c13e0e8046"},
        {"path":"generation_config.json","remote":"generation_config.json","bytes":121,"sha256":"bb52bfdd308deaea4ec800bf0165e75770b0a4e5c105963bee1b0398f4043d3e"},
        {"path":"merges.txt","remote":"merges.txt","bytes":1671853,"sha256":"8831e4f1a044471340f7c0a83d7bd71306a5b867e95fd870f74d0c5308a904d5"},
        {"path":"model-00001-of-00003.safetensors","remote":"model-00001-of-00003.safetensors","bytes":4993540568,"sha256":"b4f8c8893858a5adafb4e875b0f87499c6805d4f08b9a58be0aca7f42553e05a"},
        {"path":"model-00002-of-00003.safetensors","remote":"model-00002-of-00003.safetensors","bytes":4674299440,"sha256":"56010b47b02a338327eadb6b845bfc35c1866ee295ea44dd94676284633cda29"},
        {"path":"model-00003-of-00003.safetensors","remote":"model-00003-of-00003.safetensors","bytes":777912448,"sha256":"6dc41baca9724f45bb0be81f71b84ac380d0c2e59a37e15ecd8c879c9117b6d8"},
        {"path":"model.safetensors.index.json","remote":"model.safetensors.index.json","bytes":80118,"sha256":"fdf80f5a0470a271fd8037368efb1b4b2f4a5b0da3249e589c6bb19438b8bce8"},
        {"path":"preprocessor_config.json","remote":"preprocessor_config.json","bytes":427,"sha256":"6a5c462858acb299db0d2d967b63d520b72d178f44d1619c33fc860f25fdccbf"},
        {"path":"processing_moss_audio.py","remote":"processing_moss_audio.py","bytes":13705,"sha256":"e7e6335f02d212656e1a6cd0c72963e469e5a9a2cae7f2dd606904339327195a"},
        {"path":"special_tokens_map.json","remote":"special_tokens_map.json","bytes":613,"sha256":"76862e765266b85aa9459767e33cbaf13970f327a0e88d1c65846c2ddd3a1ecd"},
        {"path":"tokenizer_config.json","remote":"tokenizer_config.json","bytes":5404,"sha256":"443bfa629eb16387a12edbf92a76f6a6f10b2af3b53d87ba1550adfcf45f7fa0"},
        {"path":"vocab.json","remote":"vocab.json","bytes":3383407,"sha256":"87a257b04b17642a0688c98cd1df89c398bda4fee532d6f88b38a659ecb4ac8d"}
      ]
    }
  ]
}
```
