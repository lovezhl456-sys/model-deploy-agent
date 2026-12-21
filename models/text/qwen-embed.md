# qwen-embed · Qwen3 Embedding 0.6B GGUF

先按[共用流程](../../common/README.md)设置 `ID=qwen-embed`，空库权重约 0.595 GiB。核对来源与许可后执行 fetch、verify。

[Qwen/Qwen3-Embedding-0.6B-GGUF](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF/tree/370f27d7550e0def9b39c1f16d3fbaa13aa67728)

### 生成检索向量

按[共享构建](../../common/llama.md)准备 LLAMA。该 GGUF 是 Q8_0 向量模型。按本机文件的 SHA-256 与上游匹配，独立端口运行。

```bash
"$LLAMA" -m "$STORE/Qwen3-Embedding-0.6B-GGUF/Qwen3-Embedding-0.6B-Q8_0.gguf" \
  --alias qwen-embed --embedding --pooling last --host 127.0.0.1 --port 18812 --no-ui
```

在第二终端请求两个相同输入，检查数量、维度、有限值和一致性。

```bash
curl --noproxy '*' -fsS --max-time 120 http://127.0.0.1:18812/v1/embeddings \
 -H 'Content-Type: application/json' -d '{"model":"qwen-embed","input":["检索测试","检索测试"]}' |
 python3.12 -B -c 'import json,sys,math
a,b=[x["embedding"] for x in json.load(sys.stdin)["data"]]
assert len(a)==len(b)==1024 and math.isfinite(math.hypot(*a)) and math.hypot(*a)>0
assert max(abs(x-y) for x,y in zip(a,b))<0.001
print(len(a))'
```

更换模型、池化、提示模板或量化后，用新索引离线重建和对照，不覆盖旧库。停止当前实例后确认端口释放。

## 机器清单

```json
{
  "purpose": "Qwen3 Embedding 0.6B GGUF",
  "platform": "macos-arm64-or-linux",
  "ports": [
    18812
  ],
  "id": "qwen-embed",
  "sources": [
    {
      "repository": "Qwen/Qwen3-Embedding-0.6B-GGUF",
      "revision": "370f27d7550e0def9b39c1f16d3fbaa13aa67728",
      "provider": "hf",
      "folder": "Qwen3-Embedding-0.6B-GGUF",
      "files": [
        {"path":"Qwen3-Embedding-0.6B-Q8_0.gguf","remote":"Qwen3-Embedding-0.6B-Q8_0.gguf","bytes":639150592,"sha256":"06507c7b42688469c4e7298b0a1e16deff06caf291cf0a5b278c308249c3e439"}
      ]
    }
  ]
}
```
