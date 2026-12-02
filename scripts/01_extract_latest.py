"""Pull Quinnipiac and its 29 peers from the College Scorecard most-recent institution file.

Input : data/raw/Most-Recent-Cohorts-Institution*.zip (or the extracted .csv)
Output: data/processed/peers_latest.csv
"""
import zipfile
import pandas as pd
from config import RAW, PROCESSED, ALL_UNITIDS, LATEST_COLUMNS, NA_VALUES


def open_latest():
    csvs = sorted(RAW.glob("Most-Recent-Cohorts-Institution*.csv"))
    if csvs:
        return pd.read_csv(csvs[-1], usecols=LATEST_COLUMNS, na_values=NA_VALUES, low_memory=False)
    zips = sorted(RAW.glob("Most-Recent-Cohorts-Institution*.zip"))
    if not zips:
        raise SystemExit("Put Most-Recent-Cohorts-Institution_*.zip in data/raw/ (see README).")
    with zipfile.ZipFile(zips[-1]) as z:
        name = next(n for n in z.namelist() if n.endswith(".csv") and not n.startswith("__MACOSX"))
        with z.open(name) as f:
            return pd.read_csv(f, usecols=LATEST_COLUMNS, na_values=NA_VALUES, low_memory=False)


def main():
    df = open_latest()
    peers = df[df.UNITID.isin(ALL_UNITIDS)].copy()
    missing = ALL_UNITIDS - set(peers.UNITID)
    if missing:
        raise SystemExit(f"UNITIDs not found in file: {sorted(missing)}")
    PROCESSED.mkdir(parents=True, exist_ok=True)
    peers.to_csv(PROCESSED / "peers_latest.csv", index=False)
    print(f"Wrote {len(peers)} institutions to {PROCESSED / 'peers_latest.csv'}")


if __name__ == "__main__":
    main()
