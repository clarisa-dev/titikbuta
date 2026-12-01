#!/usr/bin/env python3
"""Gate standar YouTube — fail-closed.

Pemakaian:
  python3 gate.py check --video video.json --stage preflight|evaluate
                        [--standards standards.yaml] [--write]

Exit: 0 lolos, 1 ada BLOCK, 2 WARN tanpa override, 3 error input/schema/tool.
Output selalu JSON ke stdout.
"""
import argparse
import json
import os
import sys

try:
    import yaml
except ImportError:  # fail-closed: tanpa PyYAML gate tidak jalan
    print(json.dumps({"error": "PyYAML tidak tersedia; gate tidak bisa membaca standards.yaml"}))
    sys.exit(3)

STAGE_ORDER = ["idea", "script", "package", "build", "preflight", "published", "evaluated"]
CLAIM_STATUSES = {"verified", "opinion", "unverified"}
FORMATS = {"long", "short"}
SHORT_MODES = {"tes", "cliffhanger"}


def emit(obj, code):
    print(json.dumps(obj, ensure_ascii=False))
    return code


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_standards(path):
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict) or data.get("schema") != 1:
        raise ValueError("standards.yaml: schema harus 1")
    if not isinstance(data.get("rules"), list) or not data["rules"]:
        raise ValueError("standards.yaml: rules kosong")
    return data


def validate_video(v, standards):
    errs = []
    if not isinstance(v, dict):
        return ["video.json harus objek JSON"]
    if v.get("schema") != 1:
        errs.append("schema harus 1")
    if not isinstance(v.get("video_id"), str) or not v["video_id"]:
        errs.append("video_id wajib string tidak kosong")
    channels = standards.get("channels", {})
    if v.get("channel") not in channels:
        errs.append(f"channel tidak dikenal: {v.get('channel')!r}")
    if v.get("format") not in FORMATS:
        errs.append("format harus long|short")
    sm = v.get("short_mode")
    if sm is not None and sm not in SHORT_MODES:
        errs.append("short_mode harus tes|cliffhanger|null")
    if v.get("stage") not in STAGE_ORDER:
        errs.append("stage tidak valid")
    claims = v.get("claims", [])
    if not isinstance(claims, list):
        errs.append("claims harus array")
    else:
        for c in claims:
            if not isinstance(c, dict) or c.get("status") not in CLAIM_STATUSES:
                errs.append(f"claim status tidak valid: {c!r}")
    for key in ("script", "package", "publish", "metrics"):
        if key in v and not isinstance(v[key], dict):
            errs.append(f"{key} harus objek")
    pub = v.get("publish", {})
    for key in ("made_for_kids", "synthetic_disclosure"):
        if key in pub and pub[key] is not None and not isinstance(pub[key], bool):
            errs.append(f"publish.{key} harus boolean atau null")
    return errs


def resolved_short_mode(v, standards):
    if v.get("format") != "short":
        return None
    if v.get("short_mode"):
        return v["short_mode"]
    return standards.get("channels", {}).get(v.get("channel"), {}).get("default_short_mode", "tes")


# --- checks: kembalikan (lolos: bool, pesan: str) ---

def check_claims_resolved(v, std):
    bad = [c.get("id", "?") for c in v.get("claims", []) if c.get("status") == "unverified"]
    if bad:
        return False, f"klaim belum terverifikasi: {', '.join(bad)}"
    return True, "semua klaim verified/opinion"


def check_title_lint(v, std):
    title = (v.get("package", {}) or {}).get("title", "") or ""
    if not title.strip():
        return False, "judul kosong"
    if len(title) > 100:
        return False, f"judul {len(title)} karakter (>100)"
    return True, "judul ok"


def check_thumbnail_present(v, std):
    if not (v.get("package", {}) or {}).get("thumbnail"):
        return False, "video long tanpa thumbnail"
    return True, "thumbnail ada"


def check_payoff_not_cut(v, std):
    if (v.get("script", {}) or {}).get("payoff_cut") is True:
        return False, "mode tes: payoff terpotong"
    return True, "payoff tidak terpotong"


def check_payoff_cut_with_link(v, std):
    pub = v.get("publish", {}) or {}
    if not pub.get("long_video_id") or not pub.get("link_ke_long"):
        return False, "cliffhanger wajib long_video_id dan link_ke_long"
    return True, "link ke long ada"


def check_studio_matches_json(v, std):
    pub = v.get("publish", {}) or {}
    ch, sh = pub.get("content_hash"), pub.get("studio_hash")
    if not ch or not sh:
        return False, "content_hash/studio_hash belum ada (readback Studio belum dilakukan)"
    if ch != sh:
        return False, "hash draft Studio != hash video.json"
    return True, "hash Studio cocok"


def _chapter_seconds(start):
    if isinstance(start, (int, float)):
        return float(start)
    parts = str(start).strip().split(":")
    try:
        nums = [float(p) for p in parts]
    except ValueError:
        return None
    sec = 0.0
    for n in nums:
        sec = sec * 60 + n
    return sec


def check_chapters_valid(v, std):
    chapters = (v.get("package", {}) or {}).get("chapters") or []
    if len(chapters) < 3:
        return False, "long wajib >=3 chapter"
    starts = []
    for c in chapters:
        s = _chapter_seconds(c.get("start"))
        if s is None:
            return False, f"start chapter tidak terbaca: {c.get('start')!r}"
        starts.append(s)
    if starts[0] != 0:
        return False, "chapter pertama harus 00:00"
    for a, b in zip(starts, starts[1:]):
        if b - a < 10:
            return False, "tiap chapter minimal 10 detik"
    return True, "chapters valid"


def check_flags_explicit(v, std):
    pub = v.get("publish", {}) or {}
    if pub.get("made_for_kids") is None or pub.get("synthetic_disclosure") is None:
        return False, "made_for_kids/synthetic_disclosure harus eksplisit (null = BLOCK)"
    return True, "flags eksplisit"


def check_slot_free(v, std):
    if (v.get("publish", {}) or {}).get("slot_conflict") is True:
        return False, "bentrok slot jadwal"
    return True, "slot bebas"


CHECKS = {
    "claims_resolved": check_claims_resolved,
    "title_lint": check_title_lint,
    "thumbnail_present": check_thumbnail_present,
    "payoff_not_cut": check_payoff_not_cut,
    "payoff_cut_with_link": check_payoff_cut_with_link,
    "studio_matches_json": check_studio_matches_json,
    "chapters_valid": check_chapters_valid,
    "flags_explicit": check_flags_explicit,
    "slot_free": check_slot_free,
}


def rule_applies(rule, v, mode, target_stage):
    if STAGE_ORDER.index(rule.get("stage_min", "idea")) > STAGE_ORDER.index(target_stage):
        return False
    applies = rule.get("applies") or {}
    if "format" in applies and v.get("format") != applies["format"]:
        return False
    if "short_mode" in applies and mode != applies["short_mode"]:
        return False
    return True


def evaluate_verdict(v, standards, mode):
    """Vonis Shorts mode tes dari metrics.t48h."""
    if v.get("format") != "short" or mode != "tes":
        return "pending"
    cfg = standards["shorts_modes"]["tes"]
    m = (v.get("metrics", {}) or {}).get("t48h")
    if not m or m.get("views") is None:
        return "pending"
    views = m["views"]
    if views < cfg["min_views"]:
        return "inconclusive"
    stayed, apv, comments = m.get("stayed"), m.get("apv"), m.get("comments")
    if stayed is None or apv is None or comments is None:
        return "pending"
    per_1000 = comments / views * 1000 if views else 0
    if (stayed >= cfg["stayed_min"] and apv >= cfg["apv_min"]
            and comments >= cfg["comments_min"] and per_1000 >= cfg["comments_per_1000_min"]):
        return "pass"
    return "fail"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gate.py")
    sub = parser.add_subparsers(dest="cmd", required=True)
    chk = sub.add_parser("check")
    chk.add_argument("--video", required=True)
    chk.add_argument("--stage", required=True, choices=["preflight", "evaluate"])
    chk.add_argument("--standards", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "standards.yaml"))
    chk.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)

    try:
        standards = load_standards(args.standards)
        video = load_json(args.video)
    except Exception as e:
        return emit({"error": f"gagal membaca input: {e}"}, 3)

    errs = validate_video(video, standards)
    if errs:
        return emit({"error": "schema video.json tidak valid", "details": errs}, 3)

    mode = resolved_short_mode(video, standards)
    target_stage = "preflight" if args.stage == "preflight" else "evaluated"
    overrides = {o.get("rule"): o.get("reason", "") for o in video.get("overrides", []) if isinstance(o, dict)}

    results = []
    blocks = warns = 0
    for rule in standards["rules"]:
        if not rule_applies(rule, video, mode, target_stage):
            continue
        rid, check_name, sev = rule.get("id"), rule.get("check"), rule.get("severity", "block")
        fn = CHECKS.get(check_name)
        if fn is None:
            ok, msg = False, f"check tidak dikenal: {check_name} (fail-closed)"
            sev = "block"
        else:
            try:
                ok, msg = fn(video, standards)
            except Exception as e:  # crash = BLOCK
                ok, msg, sev = False, f"check crash: {e} (fail-closed)", "block"
        if ok:
            status = "pass"
        elif sev == "warn" and rid in overrides and overrides[rid]:
            status = "pass"
            msg = f"{msg} — override: {overrides[rid]}"
        elif sev == "warn":
            status = "warn"
            warns += 1
        else:
            status = "block"
            blocks += 1
        results.append({"rule": rid, "check": check_name, "severity": sev, "status": status, "message": msg})

    out = {
        "video_id": video.get("video_id"),
        "stage": args.stage,
        "short_mode": mode,
        "results": results,
        "blocks": blocks,
        "warns": warns,
    }
    if args.stage == "evaluate":
        out["verdict"] = evaluate_verdict(video, standards, mode)

    if args.write:
        video["gates"] = {r["rule"]: r["status"] for r in results}
        video["gates"]["checked_stage"] = args.stage
        if args.stage == "evaluate":
            video["verdict"] = out["verdict"]
        try:
            with open(args.video, "w", encoding="utf-8") as f:
                json.dump(video, f, ensure_ascii=False, indent=2)
        except Exception as e:
            return emit({"error": f"gagal menulis video.json: {e}", **out}, 3)

    if blocks:
        return emit(out, 1)
    if warns:
        return emit(out, 2)
    return emit(out, 0)


if __name__ == "__main__":
    sys.exit(main())
