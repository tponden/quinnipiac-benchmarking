"""Run quality checks, fit the expected-outcomes model, and write the page's JSON datasets.

Input : data/processed/peers_latest.csv, data/processed/peers_trend.csv (optional)
Output: data/processed/data.json, data/processed/trend.json, data/processed/quality_report.txt
"""
import json
import numpy as np
import pandas as pd
from config import PROCESSED, FOCAL_UNITID, ALL_UNITIDS, SHORT_NAMES, NA_VALUES

RATE_COLS = ["ADM_RATE", "RET_FT4", "C150_4", "C100_4", "C150_4_PELL", "C150_4_BLACK",
             "C150_4_HISP", "C150_4_WHITE", "PCTPELL"]
report = []


def check(ok, msg, flag=False):
    report.append(("FLAG " if flag else ("PASS " if ok else "FAIL ")) + msg)
    if not ok and not flag:
        raise SystemExit("Quality check failed: " + msg)


def quality_checks(p):
    check(set(p.UNITID) == ALL_UNITIDS, f"all {len(ALL_UNITIDS)} institutions present")
    check(p.UNITID.is_unique, "one row per institution")
    for c in RATE_COLS:
        v = p[c].dropna()
        check(v.between(0, 1).all(), f"{c} within 0-1")
    # Northeastern reports a 0% four-year rate because of its five-year co-op model.
    zero4 = p[(p.C100_4 == 0)]
    for _, r in zero4.iterrows():
        check(True, f"{r.INSTNM}: four-year graduation reported as 0%; set to missing", flag=True)
    p.loc[p.C100_4 == 0, "C100_4"] = np.nan
    nosat = p[p.SAT_AVG.isna()].INSTNM.tolist()
    if nosat:
        check(True, f"no average SAT reported (excluded from model only): {', '.join(nosat)}", flag=True)
    return p


def fit_expected(p, y):
    """OLS: rate ~ SAT + Pell share + private. Returns predictions and R^2."""
    d = p.dropna(subset=["SAT_AVG", y, "PCTPELL"])
    X = lambda f: np.column_stack([np.ones(len(f)), f.SAT_AVG, f.PCTPELL, f.CONTROL == 2])
    b = np.linalg.lstsq(X(d), d[y], rcond=None)[0]
    pred = X(d) @ b
    r2 = 1 - ((d[y] - pred) ** 2).sum() / ((d[y] - d[y].mean()) ** 2).sum()
    out = pd.Series(np.nan, index=p.index)
    out[d.index] = pred
    report.append(f"MODEL {y}: n={len(d)}, R^2={r2:.2f}, coefficients={np.round(b, 5).tolist()}")
    return out


def build_latest():
    p = pd.read_csv(PROCESSED / "peers_latest.csv", na_values=NA_VALUES)
    p = quality_checks(p)
    p["NETPRICE"] = p.NPT4_PRIV.fillna(p.NPT4_PUB)
    for y in ["C150_4", "RET_FT4"]:
        p[y + "_PRED"] = fit_expected(p, y)
    keep = ["UGDS", "ADM_RATE", "SAT_AVG", "RET_FT4", "C150_4", "C100_4", "C150_4_PELL",
            "C150_4_BLACK", "C150_4_HISP", "C150_4_WHITE", "NETPRICE", "COSTT4_A", "PCTPELL",
            "MD_EARN_WNE_P10", "GRAD_DEBT_MDN", "STUFACR", "C150_4_PRED", "RET_FT4_PRED"]
    recs = []
    for _, r in p.iterrows():
        o = {"id": int(r.UNITID), "name": SHORT_NAMES.get(r.INSTNM, r.INSTNM), "full": r.INSTNM,
             "state": r.STABBR, "type": "Private" if r.CONTROL == 2 else "Public"}
        o.update({k: (None if pd.isna(r[k]) else round(float(r[k]), 4)) for k in keep})
        recs.append(o)
    (PROCESSED / "data.json").write_text(json.dumps(recs))
    return p


def build_trend():
    path = PROCESSED / "peers_trend.csv"
    if not path.exists():
        report.append("SKIP trend: peers_trend.csv not found (run 02_extract_trends.py)")
        (PROCESSED / "trend.json").write_text("{}")
        return
    t = pd.read_csv(path, na_values=NA_VALUES)
    t["NETPRICE"] = t.NPT4_PRIV
    peers = t[(t.CONTROL == 2) & (t.UNITID != FOCAL_UNITID)]
    out = {}
    for k in ["UGDS", "RET_FT4", "C150_4", "ADM_RATE", "NETPRICE", "PCTPELL"]:
        rows = []
        for y in range(2010, int(t.YEAR.max()) + 1):
            q = t[(t.UNITID == FOCAL_UNITID) & (t.YEAR == y)][k].dropna()
            s = peers[peers.YEAR == y][k].dropna()
            if q.empty or s.empty:
                continue
            rows.append({"y": y, "q": float(q.iloc[0]), "med": float(s.median()),
                         "p25": float(s.quantile(.25)), "p75": float(s.quantile(.75)), "n": int(len(s))})
        out[k] = rows
    report.append(f"PASS trend years {int(t.YEAR.min())}-{int(t.YEAR.max())}, {len(t)} rows")
    (PROCESSED / "trend.json").write_text(json.dumps(out))


def main():
    build_latest()
    build_trend()
    (PROCESSED / "quality_report.txt").write_text("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main()
