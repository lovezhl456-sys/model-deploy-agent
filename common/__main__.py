"""Agent 的统一入口。stdout 只输出一份 JSON，默认动作只读。"""
import argparse
import json
import os
import platform
import shutil
import socket
import subprocess
import sys

from .catalog import MARK, ROOT, artifacts, catalog, require
from .store import inspect, install, store_path


def port_used(port):
    with socket.socket() as sock:
        try:
            sock.bind(("127.0.0.1", port))
            return False
        except OSError:
            return True


def main(args):
    cards = catalog()
    if args.action == "list":
        return 0, {"profiles": [dict(id=k, purpose=c["purpose"], doc=c["doc"],
                                      bytes=sum(r["size"] for r in artifacts(cards, k)))
                                for k, c in cards.items()]}
    require(args.id in cards, "未知目标，先执行 list")
    card = cards[args.id]
    if args.action == "guide":
        text = (ROOT / card["doc"]).read_text(encoding="utf-8").split(MARK, 1)[0]
        prerequisite = "common/mac-gateway.md" if "members" in card else "common/README.md"
        return 0, dict(id=args.id, first_read=prerequisite, doc=card["doc"], instructions=text.strip())
    if args.action == "probe":
        from .probe import probe
        return probe(card)
    store = store_path(args.store, ROOT)
    rows = list(artifacts(cards, args.id))
    pending, invalid, free = inspect(store, rows)
    needed = sum(r["size"] for r in pending)
    out = dict(id=args.id, doc=card["doc"], platform=card["platform"],
               files=len(rows), bytes=sum(r["size"] for r in rows),
               missing=len(pending), missing_bytes=needed, conflicts=invalid,
               first_missing=[r["name"] for r in pending[:4]], free_bytes=free)
    if args.action == "plan":
        out.update(os=platform.system(), arch=platform.machine(), ports=card["ports"],
                   transfer_space_ok=needed == 0 or free >= needed + 2**30,
                   sources=[dict(repo=s["repository"], revision=s["revision"])
                            for name in dict.fromkeys(r["model"] for r in rows)
                            for s in cards[name]["sources"]],
                   busy_ports=[p for p in card["ports"] if port_used(p)],
                   private_adapter="members" in card, phase="planned")
        return 0, out
    if invalid:
        return 3, dict(out, phase="conflict")
    if args.action == "fetch" and pending:
        require(args.confirm == args.id, "下载需要 --confirm 与目标 ID 一致")
        require(free >= needed + 2**30, "空间不足，下载阶段额外保留 1 GiB")
        require(shutil.which("curl"), "缺少 curl")
        for row in pending:
            print("fetch", row["name"], file=sys.stderr, flush=True)
            try:
                install(store, row)
            except subprocess.CalledProcessError as exc:
                raise ValueError(f"下载未完成 curl={exc.returncode} {row['name']}") from None
        return 0, dict(out, phase="fetched", downloaded=len(pending),
                       missing=0, missing_bytes=0, first_missing=[], free_bytes=shutil.disk_usage(store).free)
    return (3, dict(out, phase="missing")) if pending else (0, dict(out, phase="verified"))


def cli():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("list")
    for mode in ("plan", "verify", "fetch", "probe", "guide"):
        p = actions.add_parser(mode)
        p.add_argument("id")
        if mode not in ("probe", "guide"):
            p.add_argument("--store", required=True)
        if mode == "fetch":
            p.add_argument("--confirm", required=True)
    try:
        code, result = main(parser.parse_args())
    except (KeyError, ValueError, TypeError, OSError, RuntimeError) as exc:
        code, result = 2, dict(phase="blocked", error=str(exc) if type(exc) is ValueError else type(exc).__name__)
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(cli())
