# -*- coding: utf-8 -*-
"""Can chinh cau EN/JA voi VI (dp) de biet cau nao VI chua co ban dich.

VI la chuan (237 cau). EN/JA la ban rut gon => thieu cau => ma cau lech.
Dinh dang: in ra cac cap (VI, EN) da khop + danh sach VI thieu ban dich.
"""
import difflib
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent

GAP = -0.35


def load(f):
    p = HERE / f
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def align(vi_list, other_list):
    """Needleman-Wunsch: tra ve danh sach (i_vi, i_other) khop, va cac moc chua khop."""
    n, m = len(vi_list), len(other_list)
    sim = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(m):
            sim[i + 1][j + 1] = difflib.SequenceMatcher(
                None, vi_list[i], other_list[j]).ratio()
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    bt = [[None] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = GAP * i
        bt[i][0] = "up"
    for j in range(1, m + 1):
        dp[0][j] = GAP * j
        bt[0][j] = "left"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cands = [(dp[i - 1][j - 1] + sim[i][j], "diag"),
                     (dp[i - 1][j] + GAP, "up"),
                     (dp[i][j - 1] + GAP, "left")]
            best = max(cands, key=lambda x: x[0])
            dp[i][j] = best[0]
            bt[i][j] = best[1]
    pairs, i, j = [], n, m
    while i > 0 or j > 0:
        b = bt[i][j]
        if b == "diag":
            pairs.append((i - 1, j - 1))
            i, j = i - 1, j - 1
        elif b == "up":
            pairs.append((i - 1, None))
            i -= 1
        else:
            pairs.append((None, j - 1))
            j -= 1
    pairs.reverse()
    return pairs, dp[n][m]


def main():
    lang = sys.argv[1]
    out_path = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
    _out = out_path.open("w", encoding="utf-8") if out_path else sys.stdout

    def print(*a, **k):
        k["file"] = _out
        __builtins__.print(*a, **k)

    other = load("script_tap36_{}.json".format(lang))
    vi = load("script_tap36.json")
    if other is None or vi is None:
        raise SystemExit("thieu script")
    vi_map = {e["id"]: e for e in vi}
    ot_map = {e["id"]: e for e in other}
    total_missing = 0
    total_extra = 0
    for eid in vi_map:
        ve = vi_map[eid]
        oe = ot_map.get(eid)
        vs = [s for s in (ve.get("sentences") or [])]
        os_ = [s for s in ((oe.get("sentences") or []) if oe else [])]
        if not vs and not os_:
            continue
        pairs, score = align([s["text"] for s in vs], [s["text"] for s in os_])
        miss = [(vs[i], None) for i, j in pairs if j is None and i is not None]
        extra = [(None, os_[j]) for i, j in pairs if i is None and j is not None]
        if not miss and not extra:
            continue
        total_missing += len(miss)
        total_extra += len(extra)
        print("\n#### ELEMENT {} (act {} · vai {})  VI {} / {} {}   align={:.2f}".format(
            eid, ve.get("act"), ve.get("role"), len(vs), lang.upper(), len(os_), score))
        for i, j in pairs:
            if i is not None and j is not None:
                print("   VI[{}] ~ {}[{}]".format(vs[i]["id"], lang.upper(), os_[j]["id"]))
            elif i is not None:
                print("   >>> VI[{}] THIEU {} | {}".format(vs[i]["id"], lang.upper(), vs[i]["text"]))
            elif j is not None:
                print("   >>> THUA {}[{}] | {}".format(lang.upper(), os_[j]["id"], os_[j]["text"]))
    print("\n=== TONG: VI thieu {} cau, {} thua {} cau".format(total_missing, lang.upper(), total_extra))


main()
