#!/usr/bin/env python3
"""swipe.py - rank collected videos by how far each beat its OWN channel, then name the formula.

    python3 swipe.py collected.json
    python3 swipe.py collected.json --min 2.0 --json

Input is a list you collected - one object per video:

    [{"channel":"Some Channel","title":"...","views":412000,"url":"...","duration":613}, ...]

Raw view counts rank channel size, not ideas. A 400k video on a 2M-subscriber channel is a normal
Tuesday; a 400k video on a channel whose median is 30k is the thing worth studying. So every video
is scored as a MULTIPLE OF ITS OWN CHANNEL'S MEDIAN, which needs at least four videos per channel
to mean anything - the tool says so rather than quietly ranking on noise.

Shorts and long videos are never mixed into one median when duration is present. Add
--format shorts|long or --max-age-days N when the collection spans formats or old catalogue.
Dates are read from published_at, upload_date, published or date when present.

The formula comes from skills/yt-script/hooks.json, matched against the TITLE. It is a judgement
about the words on screen, not a claim about why the video worked.
"""
import json, os, re, statistics, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "..", "yt-script", "hooks.json")))["hooks"]

ID_FORMULAS = [
    ("The Question", r"^(kenapa|mengapa|bagaimana|apa|siapa|kapan)\b|\?\s*$"),
    ("The Comparison", r"\b(vs\.?|versus|melawan|dibanding)\b"),
    ("Before and After", r"\b(dulu|sekarang|masih ada|pernah)\b"),
    ("The Statistic", r"\b\d[\d,.]*\s?(%|juta|miliar|triliun|rb|jt)\b"),
    ("The Warning", r"\b(jangan|berhenti|sebelum)\b"),
    ("The Origin", r"\b(alasan|sebab|penyebab|karena)\b"),
]

def parse_views(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().lower().replace("\u00a0", " ")
    mult = 1.0
    m = re.search(r"(rb|ribu|k|jt|juta|m|miliar|b|triliun)\s*$", s)
    if m:
        unit = m.group(1)
        mult = {"rb": 1e3, "ribu": 1e3, "k": 1e3, "jt": 1e6, "juta": 1e6, "m": 1e6,
                "miliar": 1e9, "b": 1e9, "triliun": 1e12}[unit]
        s = s[:m.start()].strip()
    s = s.replace(" ", "")
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        parts = s.split(",")
        s = s.replace(",", ".") if len(parts) == 2 and len(parts[1]) != 3 else s.replace(",", "")
    elif s.count(".") > 1:
        s = s.replace(".", "")
    try:
        return float(s) * mult
    except ValueError:
        return None

def parse_date(v):
    if not v:
        return None
    s = str(v).strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d", "%Y%m%d"):
        try:
            d = datetime.strptime(s.replace("Z", "+0000") if fmt.endswith("%z") else s, fmt)
            return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d
        except ValueError:
            pass
    return None

def video_date(v):
    for k in ("published_at", "upload_date", "published", "date"):
        d = parse_date(v.get(k))
        if d:
            return d
    return None

def video_format(v):
    d = v.get("duration")
    try:
        d = float(d)
    except (TypeError, ValueError):
        return "unknown"
    return "shorts" if d <= 180 else "long"

def classify(title):
    scored = []
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, title, re.I))
        if n: scored.append((n, f["name"]))
    for name, pat in ID_FORMULAS:
        if re.search(pat, title, re.I):
            scored.append((1, name))
    scored.sort(reverse=True)
    return scored[0][1] if scored else "Unclassified"

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    lo = float(a[a.index("--min") + 1]) if "--min" in a else 1.5
    fmt = a[a.index("--format") + 1].lower() if "--format" in a else "all"
    max_age = float(a[a.index("--max-age-days") + 1]) if "--max-age-days" in a else None
    if fmt not in {"all", "shorts", "long"}:
        print("--format must be all, shorts or long"); sys.exit(1)
    files = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x) and x != fmt]
    if not files or not os.path.exists(files[0]): print(__doc__); sys.exit(1)
    rows = json.load(open(files[0]))
    if isinstance(rows, dict): rows = rows.get("videos", [])
    dates = [d for d in (video_date(v) for v in rows) if d]
    as_of = max(dates) if dates else None
    prepared = []
    for v in rows:
        views = parse_views(v.get("views"))
        if views is None:
            continue
        d = video_date(v)
        age = (as_of - d).days if (as_of and d) else None
        vf = video_format(v)
        if fmt != "all" and vf != fmt:
            continue
        if max_age is not None and age is not None and age > max_age:
            continue
        prepared.append({**v, "_views": views, "_format": vf, "_age_days": age})
    by = {}
    for r in prepared: by.setdefault((r.get("channel", "?"), r["_format"]), []).append(r)
    out, thin = [], []
    for (ch, vf), vids in by.items():
        views = [float(v["_views"]) for v in vids]
        med = statistics.median(views) if views else 0
        if len(views) < 4:
            thin.append((f"{ch} [{vf}]", len(views)))
            continue
        for v in vids:
            m = (float(v["_views"]) / med) if med else 0
            out.append({"channel": ch, "format": vf, "age_days": v["_age_days"], "title": v.get("title", ""),
                        "views": int(v["_views"]), "median": int(med), "multiple": round(m, 2),
                        "formula": classify(v.get("title", "")), "url": v.get("url", "")})
    out = [r for r in out if r["multiple"] >= lo]
    out.sort(key=lambda r: -r["multiple"])
    if as_json: print(json.dumps({"outliers": out, "skipped_thin_channels": thin}, indent=1)); return
    print(f"\n  {len(prepared)} usable videos across {len(by)} channel-format groups, outliers at {lo}x or better\n")
    for r in out[:25]:
        print(f"    {r['multiple']:5.2f}x  {r['views']:>9,}  vs {r['median']:>9,} median   {r['channel'][:22]:<22} [{r['format']}] {r['title'][:52]}")
        print(f"            {r['formula']}")
    if not out: print("    nothing cleared the threshold - collect more per channel or lower --min")
    if thin:
        print(f"\n  skipped {len(thin)} channel-format group(s) with under 4 videos collected - a median off one or")
        print( "  two videos is not a median: " + ", ".join(f"{c} ({n})" for c, n in thin[:6]))
    counts = {}
    for r in out: counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    if counts:
        print("\n  formulas among the outliers")
        for f, n in sorted(counts.items(), key=lambda x: -x[1]):
            print(f"    {n:2d}x  {f}")
    print()

if __name__ == "__main__":
    main()
