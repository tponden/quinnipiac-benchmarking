#!/usr/bin/env bash
# Rebuild everything from the raw College Scorecard downloads in data/raw/.
set -euo pipefail
cd "$(dirname "$0")/scripts"
python3 01_extract_latest.py
if ls ../data/raw/College_Scorecard_Raw_Data_*.zip >/dev/null 2>&1; then
  python3 02_extract_trends.py
else
  echo "Full archive not found; keeping existing data/processed/peers_trend.csv"
fi
python3 03_build_dataset.py
python3 04_build_page.py
