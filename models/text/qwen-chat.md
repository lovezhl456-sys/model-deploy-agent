# qwen-chat · Qwen3 4B Instruct 2507 GGUF

先按[共用流程](../../common/README.md)设置 `ID=qwen-chat`，空库权重约 2.326 GiB。核对来源与许可后执行 fetch、verify。

[unsloth/Qwen3-4B-Instruct-2507-GGUF](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/tree/a06e946bb6b655725eafa393f4a9745d460374c9)

### 文本推理入口

按[共享构建](../../common/llama.md)准备 LLAMA。此模型为历史文本模拟与评分用途；部署独立服务不会替换工作台当前角色。默认不锁内存。

```bash
"$LLAMA" -m "$STORE/Qwen3-4B-Instruct-2507-GGUF/Qwen3-4B-Instruct-2507-Q4_K_M.gguf" \
  --alias qwen-chat --host 127.0.0.1 --port 18811 --parallel 1 --ctx-size 4096 --no-ui
```

在第二终端用短指令验收。若返回空内容检查模型名、聊天模板与上下文，禁止把云端返回当本机结果。

```bash
curl --noproxy '*' -fsS --max-time 120 http://127.0.0.1:18811/v1/chat/completions \
 -H 'Content-Type: application/json' \
 -d '{"model":"qwen-chat","messages":[{"role":"user","content":"只写数字，11 加 4 是多少？"}],"temperature":0,"max_tokens":32}' |
 python3.12 -B -c 'import json,sys; a=json.load(sys.stdin)["choices"][0]["message"]["content"]; assert a.strip()=="15"; print("ok")'
```

用完停止自己的前台进程。本卡不启动 8795，也不改变已有裁判配置。

## 机器清单

```json
{
  "purpose": "Qwen3 4B Instruct 2507 GGUF",
  "platform": "macos-arm64-or-linux",
  "ports": [
    18811
  ],
  "id": "qwen-chat",
  "sources": [
    {
      "repository": "unsloth/Qwen3-4B-Instruct-2507-GGUF",
      "revision": "a06e946bb6b655725eafa393f4a9745d460374c9",
      "provider": "hf",
      "folder": "Qwen3-4B-Instruct-2507-GGUF",
      "files": [
        {"path":"Qwen3-4B-Instruct-2507-Q4_K_M.gguf","remote":"Qwen3-4B-Instruct-2507-Q4_K_M.gguf","bytes":2497281120,"sha256":"3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597"}
      ]
    }
  ]
}
```
