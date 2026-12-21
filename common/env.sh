# 在仓库根目录的专用 Bash 会话中 source。本文件不安装软件，不启动服务。
: "${WORK:?请先指定仓库外的新工作目录}"
: "${ID:?请先从 list 选择一个目标}"
export GUIDE="$PWD" WORK ID
export STORE="${STORE:-$WORK/models}"
export OUT="$WORK/results/$ID" PY="$WORK/envs/$ID/bin/python"
export UV_CACHE_DIR="$WORK/cache/uv"
export HF_HOME="$WORK/cache/hf"
export HF_HUB_DISABLE_TELEMETRY=1
umask 077

# 只向新目录检出固定提交，已有目录只核对，永不 reset 或 pull。
checkout_model_source() {
    local repo="$1" rev="$2" dst="$3"
    [[ "$repo" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && "$rev" =~ ^[a-f0-9]{40}$ ]] || return 2
    if [[ ! -e "$dst" && ! -L "$dst" ]]; then
        git init -q "$dst" || return 1
        git -C "$dst" fetch -q --depth 1 "https://github.com/$repo.git" "$rev" || return 1
        git -C "$dst" checkout -q --detach FETCH_HEAD || return 1
    fi
    [[ ! -L "$dst" && -d "$dst/.git" && "$(git -C "$dst" rev-parse HEAD)" == "$rev" ]] || return 1
    [[ -z "$(git -C "$dst" status --porcelain)" ]] || return 1
}

# 每张独立卡独享一个环境，已有环境不升级。
prepare_model_env() {
    local envdir="$WORK/envs/$ID"
    if [[ ! -e "$envdir" && ! -L "$envdir" ]]; then
        uv venv --python 3.12 "$envdir" || return 1
        uv pip install --python "$PY" "$@" || return 1
    fi
    [[ -x "$PY" && ! -L "$envdir" ]] || return 1
    uv pip check --python "$PY"
}
