# 独立 MLX 音频环境

适用于 Kokoro、Qwen3-ASR 和 AmphionLive 原生入口。先按[共用流程](README.md)取得目标权重。仅使用原生 Apple Silicon Python 3.12。运行时本机需要 Metal。这里固定核心依赖，传递依赖由 uv 针对目标平台求解。要精确复建定制网关的两个环境请使用配套包中的锁文件，勿混用。

```bash
test "$(uname -sm)" = "Darwin arm64"
BASE=(mlx==0.33.0 mlx-lm==0.32.2 mlx-audio==0.6.12 numpy==2.5.5 scipy soundfile soxr)
case "$ID" in
  qwen-asr) ;;
  kokoro|amphion)
    BASE+=('misaki[en,zh]' num2words spacy==3.8.21
      https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl) ;;
  *) exit 2 ;;
esac
if [[ "$ID" == amphion ]]; then
  BASE+=(fastapi 'uvicorn[standard]' websockets livekit sounddevice librosa silero-vad==6.2.1 onnxruntime==1.32.0)
fi
prepare_model_env "${BASE[@]}"
uv pip freeze --python "$PY" > "$OUT/resolved.txt"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
"$PY" -B -c 'import mlx.core as mx; assert mx.metal.is_available(); import mlx_audio'
```

若系统找不到音频库，按实际报错核对 libsndfile 和 PortAudio。词典或包缺失要回到准备步骤补齐。不要把第三方文本或真实录音送往外部服务代替本地推理。退出当前专用会话后环境变量失效。
