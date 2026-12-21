"""从每份部署卡的末尾读取其唯一的机器清单。"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = "\n## 机器清单\n\n```json\n"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def relative(name):
    require(isinstance(name, str) and all(
        re.fullmatch(r"[A-Za-z0-9_.-]+", part) and part not in (".", "..", ".git")
        for part in name.split("/")), "非法文件名")
    return name


def unique(items):
    data = dict(items)
    require(len(data) == len(items), "重复键")
    return data


def url(source, item):
    domain, sep = {
        "hf": ("huggingface.co", "/resolve/"),
        "github": ("raw.githubusercontent.com", "/"),
    }[source["provider"]]
    return f"https://{domain}/{source['repository']}{sep}{source['revision']}/{item['remote']}"


def validate(source):
    require(source["provider"] in ("hf", "github"), "来源类型无效")
    require(len(relative(source["repository"]).split("/")) == 2, "无效上游")
    require(re.fullmatch("[a-f0-9]{40}", source["revision"]), "必须固定上游提交")
    relative(source["folder"])
    require(source["files"], "空清单")
    for row in source["files"]:
        relative(row["remote"])
        relative(row["path"])
        require(type(row["bytes"]) is int and row["bytes"] > 0, "文件大小无效")
        require(re.fullmatch("[a-f0-9]{64}", row["sha256"]), "文件摘要无效")


def catalog(root=ROOT):
    cards, locations = {}, set()
    for group, pattern in (("model", "models/*/*.md"), ("stack", "stacks/*.md")):
        for path in sorted(root.glob(pattern)):
            key = path.stem
            text = path.read_text(encoding="utf-8")
            require(text.count(MARK) == 1, "清单缺失或重复 " + key)
            raw = text.split(MARK)[1].rstrip()
            require(raw.endswith("\n```"), "清单末尾错误 " + key)
            card = json.loads(raw[:-4], object_pairs_hook=unique)
            require(key == card["id"] and key not in cards and re.fullmatch("[a-z0-9-]+", key), "卡片 ID 错误")
            require(all(type(p) is int and 1024 <= p <= 65535 for p in card["ports"]), "端口无效")
            require(card["platform"] in ("macos-arm64", "cuda", "macos-arm64-or-linux"), "平台无效")
            require(bool(card["purpose"]), "缺少用途")
            card["doc"] = path.relative_to(root).as_posix()
            if group == "model":
                require(card["sources"] and "members" not in card, "模型来源缺失")
                for source in card["sources"]:
                    validate(source)
                    for row in source["files"]:
                        dest = (source["folder"] + "/" + row["path"]).casefold()
                        require(dest not in locations, "重复目标路径")
                        locations.add(dest)
            else:
                members = card["members"]
                require(card["atd_bits"] in (8, 16) and card["text_bits"] in (4, 8), "组合精度无效")
                require(card["engine"] and isinstance(card["policies"], list), "组合标识缺失")
                require(members and len(set(members)) == len(members) and
                        all(m in cards and "sources" in cards[m] for m in members), "组合依赖不正确")
            cards[key] = card
    require(cards, "未找到部署卡")
    for key, card in cards.items():
        for dep in card.get("requires", []):
            require(dep in cards and dep != key and "sources" in cards[dep]
                    and not cards[dep].get("requires"), "仅支持一级模型依赖")
    return cards


def artifacts(cards, key):
    card = cards[key]
    models = card.get("members", [key])
    extra = [dep for model in models for dep in cards[model].get("requires", [])]
    for model in dict.fromkeys(models + extra):
        for source in cards[model]["sources"]:
            for row in source["files"]:
                yield dict(model=model, name=source["folder"] + "/" + row["path"],
                           size=row["bytes"], sha256=row["sha256"], url=url(source, row))
