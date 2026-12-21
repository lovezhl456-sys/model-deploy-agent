"""仅向约定的回环端口读取健康状态，不回显服务返回的私有字段。"""
import http.client
import json

from .catalog import require


def health(port):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=4)
    try:
        conn.request("GET", "/health")
        response = conn.getresponse()
        if response.status != 200:
            return {}
        obj = json.loads(response.read(65536))
        return obj if isinstance(obj, dict) else {}
    except (ValueError, OSError, http.client.HTTPException):
        return {}
    finally:
        conn.close()


def probe(card, read=health):
    require("members" in card, "独立模型请按部署卡验收")
    gw, atd = read(8795), read(9300)
    checks = {
        "atd": atd.get("ok") is True and atd.get("model") == "fishaudio/realtime1-mini-atd"
               and atd.get("tick_ms") == 320,
        "precision": atd.get("text_bits") == card["atd_bits"] and gw.get("text_bits") == card["text_bits"],
        "gateway": gw.get("service") == "fish-realtime-mac" and gw.get("ok") is True,
        "engine": gw.get("thinker") == card["engine"],
    }
    idle = gw.get("sessions") == 0 and gw.get("generations") == 0 and atd.get("sessions") == 0
    if card["policies"]:
        policies = gw.get("evaluation_policies")
        checks["policies"] = isinstance(policies, list) and all(p in policies for p in card["policies"])
        checks["voice"] = gw.get("tts") == "mlx-community/Kokoro-82M-bf16"
        checks["reader"] = gw.get("reader") == "SenseVoiceSmall-int8"
    else:
        checks["voice"] = str(gw.get("tts", "")).startswith("macOS ")
    if card["id"] == "amphion-voice":
        native = read(8796)
        checks["native"] = (native.get("service") == "amphion-live-mac"
                            and native.get("ok") is True and native.get("model") == card["engine"])
        idle = idle and native.get("sessions") == 0 and native.get("generations") == 0
    ok = all(checks.values())
    return (0 if ok else 3), dict(phase="healthy" if ok else "not_ready", checks=checks, idle=ok and idle)
