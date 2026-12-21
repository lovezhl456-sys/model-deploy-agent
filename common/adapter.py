"""仅在新 Fish 工作副本中导入用户自备、摘要完全匹配的网关适配层。"""
import argparse
import hashlib
import io
import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

from .catalog import ROOT, relative, require

DIGEST = "a3285ef98b0c6f2f76ff104e72f67e3bcf88681c7e7c5b9e1197991f14bbeaac"
UPSTREAM = "062d240559d4446204c5b88ef2ceecc5de17580b"


def archive(source):
    require(source.is_file() and source.stat().st_size < 1024 * 1024, "需要单独提供适配包")
    content = source.read_bytes()
    require(hashlib.sha256(content).hexdigest() == DIGEST, "适配包摘要不符")
    with zipfile.ZipFile(io.BytesIO(content)) as package:
        items = {relative(i.filename): package.read(i) for i in package.infolist()}
        require(len(items) == len(package.infolist()) == 45, "适配包条目异常")
        return items


def install(files, checkout):
    checkout = checkout.resolve(strict=True)
    require(not checkout.is_relative_to(ROOT), "须使用仓库外的 Fish 工作副本")
    require((checkout / ".git").is_dir() and (checkout / "realtime/atd_server/server.py").is_file(),
            "缺少独立的 Fish 源码仓库")
    def git(*args):
        return subprocess.check_output(["git", "-C", str(checkout), *args],
                                       stderr=subprocess.DEVNULL).strip()
    require(git("rev-parse", "HEAD").decode() == UPSTREAM, "Fish 源码版本不符")
    require(not git("status", "--porcelain"), "请换用新的干净 Fish 副本")
    dest = checkout / "local_mac"
    dest.mkdir(mode=0o700)
    for name, data in files.items():
        target = dest / relative(name)
        target.parent.mkdir(mode=0o700, exist_ok=True, parents=True)
        with target.open("xb") as stream:
            stream.write(data)
        require(target.read_bytes() == data, "适配层写入不完整")


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--install-into", type=Path)
    args = parser.parse_args()
    try:
        files = archive(args.archive)
        if args.install_into is not None:
            install(files, args.install_into)
    except (OSError, ValueError, subprocess.CalledProcessError, zipfile.BadZipFile) as exc:
        print(json.dumps({"phase": "blocked", "error": str(exc) if type(exc) is ValueError
                          else type(exc).__name__}, ensure_ascii=False))
        return 2
    print(json.dumps({"phase": "imported" if args.install_into else "checked", "files": len(files)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
