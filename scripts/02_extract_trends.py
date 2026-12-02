"""Stream the annual MERGED files from the full College Scorecard archive and keep only peer rows.

The archive is ~550 MB, so files are read straight from the zip without extracting, and
lines are pre-filtered on their leading UNITID before being parsed.

Input : data/raw/College_Scorecard_Raw_Data_*.zip
Output: data/processed/peers_trend.csv  (one row per institution per data-file year)
"""
import csv
import io
import re
import zipfile
from config import RAW, PROCESSED, ALL_UNITIDS, TREND_COLUMNS

FIRST_YEAR = 2009


def main():
    zips = sorted(RAW.glob("College_Scorecard_Raw_Data_*.zip"))
    if not zips:
        raise SystemExit("Put College_Scorecard_Raw_Data_*.zip in data/raw/ (see README).")
    prefixes = tuple(f"{u}," for u in ALL_UNITIDS)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    out_path = PROCESSED / "peers_trend.csv"
    n = 0
    with zipfile.ZipFile(zips[-1]) as z, open(out_path, "w", newline="") as out:
        w = csv.writer(out)
        w.writerow(["YEAR", *TREND_COLUMNS])
        for name in sorted(z.namelist()):
            m = re.fullmatch(r"MERGED(\d{4})_\d{2}_PP\.csv", name)
            if not m or int(m.group(1)) < FIRST_YEAR:
                continue
            year = int(m.group(1))
            with z.open(name) as f:
                text = io.TextIOWrapper(f, encoding="utf-8-sig", errors="replace")
                header = next(csv.reader([text.readline()]))
                idx = [header.index(c) if c in header else None for c in TREND_COLUMNS]
                for line in text:
                    if line.startswith(prefixes):
                        row = next(csv.reader([line]))
                        w.writerow([year, *[row[i] if i is not None else "" for i in idx]])
                        n += 1
            print(f"  {name}: done")
    print(f"Wrote {n} rows to {out_path}")


if __name__ == "__main__":
    main()
