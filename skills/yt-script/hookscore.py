#!/usr/bin/env python3
"""hookscore.py - diagnostic checklist for a YouTube hook before you waste a take on it.

Five properties, 0-100 each, shown as diagnostics only. The combined index is uncalibrated: it
can help you compare drafts inside one sitting, but it is not a verdict and not a prediction.

    python3 hookscore.py hooks.txt            # one hook per line, ranked by diagnostic index
    python3 hookscore.py --hook "one line"    # diagnose a single hook
    python3 hookscore.py --json hooks.txt     # machine-readable

WHAT THIS CAN AND CANNOT TELL YOU. Measured against 74 real short-form hooks (first 15 seconds of
auto-captions, top-8 and bottom-8 by views across five channels): it separates deliberately bad
hooks from real ones well, and it separates a creator's own hits from their own misses barely at
all. Treat a missing checklist item as a reason to look again, never a high index as a promise.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json")))["hooks"]

FILLER = {"basically","actually","literally","just","really","very","so","kind","sort","like",
          "guys","hey","welcome","today","video","subscribe","channel",
          "jadi","nah","ya","iya","oke","gitu","kayak","sebenarnya","intinya","teman","teman-teman"}
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","game","changer","secret",
         "powerful","ultimate","best","revolutionary","mind","blowing","unbelievable",
         "terbesar","terbaik","rahasia","gila","dahsyat","mengejutkan","viral","luar","biasa"}
CONCRETE = re.compile(r"\b(\d[\d,.]*\s?(%|k|m|x|s|m|h|rb|jt|detik|menit|jam|hari|minggu|bulan|tahun|juta|miliar|triliun|persen)?|\$\d|rp\s?\d|\d+\s?(second|minute|hour|day|week|month|year)s?)\b", re.I)
YOU = re.compile(r"\b(you|your|you're|youre|yourself|kamu|anda|kalian|penonton)\b", re.I)
STAKE = re.compile(r"\b(lose|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead|bangkrut|pailit|mati|meninggal|hilang|kehilangan|rugi|kerugian|gagal|tutup|ditutup|berhenti|risiko|bahaya|utang|modal)\b", re.I)
CURIOSITY = re.compile(r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually|kenapa|mengapa|bagaimana|apa|siapa|kapan|mana|tapi|tetapi|namun|padahal|ternyata|hampir|nyaris|alasan|sebab)\b", re.I)

def words(t): return re.findall(r"[a-z0-9'%$.]+", t.lower())

def specificity(t):
    w = words(t)
    if not w: return 0
    nums = len(CONCRETE.findall(t))
    vague = sum(1 for x in w if x in VAGUE)
    filler = sum(1 for x in w if x in FILLER)
    s = 34 + nums * 22 - vague * 16 - filler * 5
    # Proper nouns that are not sentence-initial read as named things. Title Case hooks
    # capitalize nearly every word, so do not count that typography as evidence of names.
    toks = [x.strip(".,!?;:\"'()[]") for x in t.split()]
    capped = [x for x in toks[1:] if x[:1].isupper()]
    if toks and len(capped) / max(1, len(toks) - 1) <= 0.6:
        s += min(18, 6 * len(capped))
    return max(0, min(100, s))

def address(t):
    n = len(YOU.findall(t))
    first = 30 if YOU.search(" ".join(t.split()[:6])) else 0
    return max(0, min(100, 26 + n * 20 + first))

def stakes(t):
    n = len(STAKE.findall(t))
    return max(0, min(100, 22 + n * 26 + (14 if CONCRETE.search(t) else 0)))

def curiosity(t):
    n = len(CURIOSITY.findall(t))
    q = 18 if t.strip().endswith("?") else 0
    # a hook that resolves itself has no gap left
    closed = -18 if re.search(r"\b(because|so that|which means|karena|sehingga|artinya|jadi)\b", t, re.I) else 0
    return max(0, min(100, 24 + n * 17 + q + closed))

def brevity(t):
    n = len(words(t))
    if n == 0: return 0
    # 9-24 words is the band a spoken hook lands in at ~150wpm inside 10 seconds
    if 9 <= n <= 24: return 100
    if n < 9:  return max(30, 100 - (9 - n) * 11)
    return max(10, 100 - (n - 24) * 7)

PROPS = [("SPECIFICITY", specificity), ("ADDRESS", address), ("STAKES", stakes),
         ("CURIOSITY", curiosity), ("BREVITY", brevity)]

def classify(t):
    best, hits = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, t, re.I))
        if n > hits: best, hits = f, n
    return (best["name"] if best else "Unclassified"), hits

def score(t):
    parts = {n: fn(t) for n, fn in PROPS}
    vals = list(parts.values())
    diagnostic_index = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    name, hits = classify(t)
    return parts, diagnostic_index, name, hits

def checklist(t, parts):
    return {
        "concrete_number_or_name": bool(CONCRETE.search(t)) or parts["SPECIFICITY"] >= 55,
        "audience_address": bool(YOU.search(t)),
        "stake_named": bool(STAKE.search(t)),
        "curiosity_gap": bool(CURIOSITY.search(t)) or t.strip().endswith("?"),
        "spoken_length_9_24_words": 9 <= len(words(t)) <= 24,
    }

def report(t, parts, diagnostic_index, name, hits):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {k:<12} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'INDEX':<12} {diagnostic_index:3d}  diagnostic only, uncalibrated")
    print(f"    formula      {name}" + (f"  ({hits} pattern{'s' if hits != 1 else ''} matched)" if hits else "  (no formula matched - that is usually a summary, not a hook)"))
    low = min(parts, key=parts.get)
    print(f"    weakest      {low} - {FIX[low]}")
    missing = [k for k, ok in checklist(t, parts).items() if not ok]
    print(f"    checklist    {'all present' if not missing else 'missing: ' + ', '.join(missing)}")

FIX = {
 "SPECIFICITY": "swap one adjective for a number, a name or a date",
 "ADDRESS": "say 'you' in the first six words",
 "STAKES": "name what it costs them to keep doing it the current way",
 "CURIOSITY": "cut the half of the sentence that answers itself",
 "BREVITY": "9 to 24 words. Read it out loud and stop where you run out of breath",
}

def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if "--hook" in a:
        lines = [a[a.index("--hook") + 1]]
    elif a and os.path.exists(a[0]):
        lines = [l for l in open(a[0]).read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1 if not a else 0)
    out = []
    for t in lines:
        parts, diagnostic_index, name, hits = score(t)
        out.append({"hook": t.strip(), "properties": parts, "diagnostic_index": diagnostic_index,
                    "calibrated": False, "checklist": checklist(t, parts), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["diagnostic_index"])
    if as_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out], indent=1)); return
    for r in out:
        report(r["hook"], r["properties"], r["diagnostic_index"], r["formula"], r["matched"])
    if len(out) > 1:
        print(f"\n  highest diagnostic index: {out[0]['hook'].strip()}  ({out[0]['diagnostic_index']}, uncalibrated)\n")

if __name__ == "__main__":
    main()
