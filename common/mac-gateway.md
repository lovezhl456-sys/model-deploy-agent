# Apple Silicon 定制组合

为同一台机器准备一个组合。三个入口互斥。它们复现的是定制的 8795 网关，公开 Fish 上游的 CUDA 服务、原版 llama-server 或 AmphionLive 原生 WebSocket 均不具有完全相同的协议和策略。

## 1. 先核对材料

必须有用户通过私有渠道交给目标机器的 `fish-local-mac.zip`。本仓库不分发它。没有时把状态写成 `blocked: missing_adapter`，可以列出相应[独立模型](../README.md)可完成的部分，不要下载整套权重后才报错。不要用网上的同名压缩包或修改校验值。适配器只对应此快照。

用新的 Bash 会话，从本仓库根开始。`ID` 取 `fish-voice`、`amphion-voice`、`moss-turn` 之一。以下示例假定在目标机已经设置了 `ADAPTER` 的绝对路径。工作区用用户专用的新路径，勿共享给其他写入者。

```bash
set -euo pipefail
test "$(uname -sm)" = "Darwin arm64"
export ID="${ID:?选择一个组合}"
case "$ID" in fish-voice|amphion-voice|moss-turn) ;; *) exit 2 ;; esac
export WORK="$HOME/model-runs/$ID"
export FISH="$WORK/fish-realtime" MAC="$WORK/fish-realtime/local_mac"
export STORE="$MAC/models"
source common/env.sh
python3.12 -B -m common.adapter --archive "${ADAPTER:?请提供适配包绝对路径}"
python3.12 -B -m common plan "$ID" --store "$STORE"
```

只有输出 checked、45 份文件且通过[共用预检](README.md)才继续。须有 Git、Python 3.12、uv、Xcode 命令行工具。Thinker 另需 CMake。不自动安装系统组件。不要把正在运行的旧实例当作本次启动成功，或为释放 9300、8795、8796 而停止他人任务。

## 2. 新建源码副本并导入本机适配

仅执行一次。导入器要求固定提交、干净的 Fish 工作副本且不存在 local_mac。导入成功后检查包内 NOTICE、许可证、安装依赖和脚本。若已导入且仅下载中断，直接从第 3 步重试。

```bash
mkdir -p "$WORK/src" "$OUT"
checkout_model_source fishaudio/fish-realtime 062d240559d4446204c5b88ef2ceecc5de17580b "$FISH"
python3.12 -B -m common.adapter --archive "$ADAPTER" --install-into "$FISH"
git -C "$FISH" check-ignore local_mac/manage.py >/dev/null || printf '\n/local_mac/\n' >> "$FISH/.git/info/exclude"
```

## 3. 取件、装环境

确认授权后执行。旧版 MOSS 不需要第二环境。首次准备新目录时才创建虚拟环境，已有环境先核对，不重建覆盖。

```bash
cd "$GUIDE"
python3.12 -B -m common fetch "$ID" --store "$STORE" --confirm "$ID"
python3.12 -B -m common verify "$ID" --store "$STORE"
cd "$MAC"
test ! -e .venv
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock
uv pip check --python .venv/bin/python
if [[ "$ID" != moss-turn ]]; then
  checkout_model_source AmphionTeam/AmphionLive 80337366cbf59d566178c95795e59ecc597f2695 "$MAC/vendor/AmphionLive"
  second="$MAC/vendor/AmphionLive/mac/.venv"
  test ! -e "$second"
  uv venv --python 3.12 "$second"
  uv pip install --python "$second/bin/python" -r amphion-requirements.lock
  uv pip check --python "$second/bin/python"
fi
```

Fish 也使用第二环境的音频依赖。仅使用该目录不代表加载了 9B 权重。若依赖安装中断，核对环境路径、锁文件和失败包，使用同一条 pip install 恢复。不可把本机虚拟环境、旧进程号、Metal 编译结果或凭据从源机复制过来。

## 4. 返回选定的组合卡启动，随后交叉验证

卡片中的 start 会在后台创建服务。命令必须从 `$MAC` 执行，记录本次启动的进程及目录。若用户要求先安装不启动，则在启动前结束并标明未验证推理。

```bash
cd "$GUIDE"
python3.12 -B -m common probe "$ID"
```

必须是 healthy、所有模型身份匹配，且无活跃会话，才能安排试呼。再从 `$MAC` 检查同一组合的 status 以确认归属。使用授权的单声道测试音频，避免静音文件。若没有录音，macOS 可在私有产物目录生成无个人信息的短问题。

```bash
cd "$MAC"
say -v Tingting -o "$OUT/question.aiff" '三加二等于几？'
.venv/bin/python -B client.py ask "$OUT/question.aiff" --wire pcm --out "$OUT/first-call"
```

若系统未安装此音色，用已有的授权 WAV 替换并注明语言。首次试呼使用新的输出路径。核对 `trace.json` 中会话建立、输入接收、回应结束和可播放的 `reply-1.wav`。本机复听应答内容。仅有健康检查不能判断可听性。单次问答也不足以证明全双工，需另外以两段已知音频配合 `client.py ask "$FIRST" "$SECOND" --barge` 检查插话、停止旧语音与继续回应。MOSS 不按流式双工验收。

关闭时按本次组合卡的 stop 操作。先检查本次管理器与进程归属、会话数和推理数。遇到忙碌或身份不符时停止清理并说明。停止后用 plan 验证对应端口释放；保留已验证权重。故障仅在本机查看 `$MAC/logs`，报告失败阶段、错误类别和脱敏摘要。
