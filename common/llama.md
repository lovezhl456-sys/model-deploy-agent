# llama.cpp 共用构建

适用于独立 Thinker、Qwen Chat 和 Embedding。先完成[工作目录与权重](README.md)。固定源码与本机 Thinker 构建基线一致，独立版不包含定制网关的会话回退补丁。需要 CMake、C++ 编译器。macOS 需要 Xcode 命令行工具。若使用 Linux，此处仅准备 CPU 运行，不能套用 Mac 的性能结论。

```bash
SRC="$WORK/src/llama.cpp"
checkout_model_source ggml-org/llama.cpp e922afc6eaafefa3aafe1ef5a806643171b46841 "$SRC"
case "$(uname -sm)" in
  'Darwin arm64') FLAGS=(-DGGML_METAL=ON -DGGML_METAL_EMBED_LIBRARY=ON -DGGML_ACCELERATE=ON) ;;
  Linux*) FLAGS=(-DGGML_NATIVE=ON) ;;
  *) exit 2 ;;
esac
cmake -S "$SRC" -B "$WORK/build" -DCMAKE_BUILD_TYPE=Release "${FLAGS[@]}" \
  -DLLAMA_BUILD_UI=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_SERVER=ON
cmake --build "$WORK/build" --target llama-server -j 4
LLAMA="$WORK/build/bin/llama-server"
test -x "$LLAMA"
```

再按目标卡传入模型、端口和模式。复用时检查启动日志确实加载指定文件，HTTP 200 还须核对返回语义。构建目录不得跨架构复制。
