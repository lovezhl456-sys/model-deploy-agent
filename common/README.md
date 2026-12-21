# Agent 共用执行流程

使用专用 Bash 会话。每段命令出错就停止当前阶段，查清原因后从失败处继续。工具只需要 Python 3.12 标准库，下载另需 curl，准备运行环境可能需要 Git、uv 和本地编译工具。

## 1. 规划，只读

在项目根目录设置 `ID` 和 `WORK`。以下以独立 Silero 为例，换任务时同时换目标与仓库外的新工作目录。每个工作目录只由一个 Agent 写入。若是 `stacks/` 下的组合，先按 [Mac 网关装配](mac-gateway.md)指定 STORE 和检查配套包，再执行计划。

```bash
set -euo pipefail
export ID=silero
export WORK="$HOME/model-runs/$ID"
export STORE="$WORK/models"
source common/env.sh
uname -sm
python3.12 -B -m common plan "$ID" --store "$STORE"
```

- 读 `platform`、`sources`、`bytes`、`missing_bytes`、`free_bytes`、`busy_ports`、`conflicts`。plan 会流式校验已有文件，按剩余体积估算下载量。`transfer_space_ok` 只覆盖下载，返回码 0 只代表检查完成。任何冲突或占用先定位，不能覆盖或杀进程。端口探测只检查当时的回环 TCP，启动前还要复核。
- macOS 用 `sysctl -n hw.memsize` 和 `vm_stat` 查物理内存与压力，Linux 看 `free -h`，CUDA 另查 `nvidia-smi` 与框架设备可用性。MLX 卡仅用于原生 arm64 macOS。磁盘大小不等于峰值内存；下载器额外保留 1 GiB，编译、虚拟环境和运行缓存另算。组合的参考设备为 32 GiB Apple Silicon 单路，保守先留权重外 12 GiB 工作空间。设备不匹配时报告缺口，别切到未经批准的远程 API。
- 根据卡片核对上游许可、网络和执行范围。下载工具不带登录凭据，不读取用户 curl 配置。需要许可或网络不可用时，允许在有权访问的机器上执行相同的 fetch，传输整个模型子目录后在目标机重新 verify。禁止关闭 TLS 校验。

## 2. 取件与复核

以下在获得对应下载授权后执行。若已有材料直接 verify。若根目录已有别的用途，换新目录。

```bash
cd "$GUIDE"
python3.12 -B -m common fetch "$ID" --store "$STORE" --confirm "$ID"
python3.12 -B -m common verify "$ID" --store "$STORE"
mkdir -p "$WORK/src" "$OUT"
```

文件通过长度和 SHA-256 才原子落盘。中断后重跑只补未完成文件，大文件按整个文件重取。冲突时保留原件，换空目录；下载锁不会清除额外文件。把模型仓库里的 Python 和二进制权重视作第三方代码，先审查来源，在隔离环境中运行。不要在不受信任的共享目录中操作。

## 3. 执行和恢复

回到 list 给出的卡片，继续同一 Bash 会话。命令假设 `GUIDE` 指向仓库、`STORE` 指向模型根、`OUT` 指向本次私有产物、`PY` 指向目标独立环境。独立卡的端口分配与定制组合不同。

- `checkout_model_source` 只接受固定 Git 提交。已存在的源码不一致、存在改动或环境不完整时，使用新的 WORK。不要复用别人写入的环境。构建前先读固定版本的安装脚本及第三方依赖。
- 服务命令以前台方式给出。由 Agent 用独立进程会话启动并保留句柄，在另一个终端复用变量做检查。只绑定回环，不注册登录项。失败时只终止自己启动的进程，确认端口释放；不要删权重、清理其他项目或重置用户工作树。
- 使用获准的短语音，建议 16 kHz 单声道 PCM16 WAV，变量名 `WAV`。语音测试在本地生成或提供，无需真实客户录音。未指定输入时，可先做离线工件检查，明确哪些功能未实测。
- CLI 退出码 0 表示本阶段完成，2 表示输入、网络或环境错误，3 表示缺件、内容冲突或探针不符。看 JSON 的 `phase`。plan 和 verify 不安装、不启动；fetch 只写模型文件；probe 只检查已运行的三套组合。启动和测试由 Agent 按卡片执行。

交付形如 `target / revision / platform / verified_files / health / functional_test / remaining / stop`。分别写明通过、失败或未测。如果输出包含用户路径、私有提示或原始音频，不把它拷入共享报告。
