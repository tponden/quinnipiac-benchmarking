# Quinnipiac University: Peer Benchmarking Snapshot

An institutional-effectiveness style analysis comparing Quinnipiac University with the 29 institutions in its IPEDS custom comparison group, built entirely from public federal data.

**[View the interactive dashboard →](https://YOUR-GITHUB-USERNAME.github.io/quinnipiac-benchmarking/)**

The dashboard covers retention, completion, affordability, post-graduation outcomes and equity in completion. It includes:

- **At a glance:** five headline measures against the private-peer median, with rank.
- **Decision brief:** findings, plus the questions I would want to explore next.
- **Fifteen-year trends:** Quinnipiac against the median and middle half of its private peers, 2010 to the present.
- **Benchmark explorer:** any of 12 measures across all 30 institutions, filterable to private peers.
- **Performance against entering profile:** actual versus model-expected graduation and retention.
- **Equity in completion:** graduation rates by Pell status and race/ethnicity against peers.
- **Data table and methods:** the full dataset, sortable, with definitions and quality checks.

## Key findings

1. First-year retention (89.1%) is 3.4 points above the private-peer median, up from just below the median in 2010.
2. Given its entering students' average SAT and Pell share, Quinnipiac's retention and graduation run 3.6 and 3.5 points above what a peer-group model predicts. That ranks 3rd and 5th of 28 institutions.
3. The four-year graduation rate (74.5%) and median earnings ten years after entry ($87.6K) are both above the private-peer median.
4. Net price ($41.7K) is above the private-peer median, and Pell recipients graduate 7.4 points below the overall rate. That gap is somewhat wider than at the typical private peer.

These are starting points for inquiry, not conclusions. See the decision brief on the dashboard.

## Data

| Source | File | Used for |
|---|---|---|
| U.S. Dept. of Education, [College Scorecard](https://collegescorecard.ed.gov/data) (Nov 2026 release) | `Most-Recent-Cohorts-Institution_*.zip` (24 MB) | Current snapshot |
| Same | `College_Scorecard_Raw_Data_*.zip` (~550 MB) | Annual trends, 2009–10 to 2025–26 |
| NCES IPEDS 2025 Data Feedback Report, Quinnipiac University | Comparison group list | Peer set (29 institutions) |

The raw downloads are not committed (see `.gitignore`). The filtered, processed files in `data/processed/` are small and included.

## Reproduce it

```bash
pip install -r requirements.txt
# Download both Scorecard files into data/raw/, then:
./run_all.sh
```

| Step | Script | What it does |
|---|---|---|
| 1 | `01_extract_latest.py` | Reads the 3,379-column national file and keeps the 30 institutions by IPEDS UNITID |
| 2 | `02_extract_trends.py` | Streams 17 annual files straight from the compressed archive and pre-filters rows by UNITID, without extracting 1.5 GB to disk |
| 3 | `03_build_dataset.py` | Runs automated quality checks, fits the expected-outcomes model, computes peer medians and percentile bands, and writes the JSON datasets and `quality_report.txt` |
| 4 | `04_build_page.py` | Injects the data into `template.html` and writes the self-contained `docs/index.html` |

Re-running against next year's Scorecard release refreshes the entire dashboard, with no manual re-keying. To benchmark a different institution, change `FOCAL_UNITID` and `PEER_UNITIDS` in `scripts/config.py`.

## Quality checks

`03_build_dataset.py` stops the build if a hard check fails, and records flags for known data quirks:

- All 30 UNITIDs present, with one row each.
- Every rate falls within 0–100%.
- Northeastern University reports a 0% four-year graduation rate because of its five-year co-op model. It is set to missing, not charted as zero.
- Institutions with no reported SAT average are excluded from the model only.
- Marist College appears as "Marist University" in current federal data.

## Methods and caveats

- **Peer medians exclude Quinnipiac.** Ranks are among the 19 private institutions, Quinnipiac included.
- **Expected outcomes model.** Ordinary least squares fits each rate on average SAT, Pell share and a private-sector indicator, across 28 institutions (R² = 0.77 for graduation, 0.76 for retention). It is descriptive: it does not control for program mix or other institutional differences.
- **Net price.** Public net price reflects in-state students, so the default comparison is with private peers. Trend dollars are nominal.
- **Trend years.** These are Scorecard data-file years. Outcome measures describe earlier entering cohorts.
- **Subgroup rates.** Graduation rates for student subgroups can rest on small cohorts and should be read as signals to investigate.
- This is an independent analysis using public data. It is not an official Quinnipiac University product, and figures may differ from internally reported values.

## Repository layout

```
├── docs/index.html          # the dashboard (GitHub Pages serves this folder)
├── scripts/
│   ├── config.py            # focal institution, peer group, column lists
│   ├── 01_extract_latest.py
│   ├── 02_extract_trends.py
│   ├── 03_build_dataset.py
│   ├── 04_build_page.py
│   └── template.html        # page layout and charts (vanilla JS/SVG, no dependencies)
├── data/processed/          # filtered datasets, JSON and quality report
├── run_all.sh
└── requirements.txt
```

---

Timothy M. Ponden · tponden@gmail.com
