"""在外部的用户私有目录内下载和验证，只新增，不覆盖。"""
import hashlib
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from .catalog import require


def store_path(value, repo):
    base = Path(value).expanduser()
    require(base.is_absolute() and ".." not in base.parts, "请传绝对路径")
    require(not base.is_symlink(), "存储根目录不能是软链接")
    base = base.resolve()
    require(base != Path(base.anchor) and base != Path.home() and
            not base.is_relative_to(repo) and not repo.is_relative_to(base), "须使用仓库外独立存储目录")
    return base


def target(base, row):
    dst = base / row["name"]
    require(dst.resolve() == dst and dst.is_relative_to(base), "目标路径包含软链接或越界")
    return dst


def check(path, row):
    require(not path.is_symlink(), "禁止软链接")
    if not path.exists():
        return "missing"
    if not path.is_file() or path.stat().st_size != row["size"]:
        return "conflict"
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for part in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            h.update(part)
    return "ok" if h.hexdigest() == row["sha256"] else "conflict"


def download(row, temp):
    # curl 的用户配置可能附带凭据或改写输出。只接收 HTTPS，失败不打印重定向地址。
    subprocess.run(["curl", "-q", "--fail", "--silent", "--location",
                    "--proto", "=https", "--proto-redir", "=https",
                    "--connect-timeout", "20", "--speed-limit", "1024", "--speed-time", "90",
                    "--max-filesize", str(row["size"]), "--output", str(temp), row["url"]],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def install(base, row, retrieve=download):
    dst = target(base, row)
    dst.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    require(target(base, row) == dst, "目标路径有变")
    with tempfile.TemporaryDirectory(dir=dst.parent, prefix=".incoming-") as folder:
        temp = Path(folder) / "payload"
        retrieve(row, temp)
        require(check(temp, row) == "ok", "下载数据与锁不符 " + row["name"])
        temp.chmod(0o600)
        # 同一文件系统内原子发布，若目标被其他任务创建则失败。
        os.link(temp, dst)


def inspect(base, rows):
    pending, invalid = [], []
    for row in rows:
        state = check(target(base, row), row)
        if state == "missing":
            pending.append(row)
        if state == "conflict":
            invalid.append(row["name"])
    existing = next(p for p in (base, *base.parents) if p.exists())
    require(existing.is_dir(), "目录不可用")
    return pending, invalid, shutil.disk_usage(existing).free
