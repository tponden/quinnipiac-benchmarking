"""Shared settings: the focal institution and its IPEDS custom comparison group."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
DOCS = ROOT / "docs"

FOCAL_UNITID = 130226  # Quinnipiac University

# Custom comparison group Quinnipiac designated in its 2025 IPEDS Data Feedback Report.
PEER_UNITIDS = {
    196079: "Binghamton University",
    217165: "Bryant University",
    128771: "Central Connecticut State University",
    212054: "Drexel University",
    198516: "Elon University",
    165699: "Endicott College",
    129242: "Fairfield University",
    191241: "Fordham University",
    191649: "Hofstra University",
    191968: "Ithaca College",
    192819: "Marist University",  # listed as Marist College in IPEDS DFR
    167358: "Northeastern University",
    214777: "Pennsylvania State University-Main Campus",
    217402: "Providence College",
    186380: "Rutgers University-New Brunswick",
    130253: "Sacred Heart University",
    186584: "Seton Hall University",
    130493: "Southern Connecticut State University",
    195809: "St. John's University-New York",
    196413: "Syracuse University",
    129020: "University of Connecticut",
    130943: "University of Delaware",
    129525: "University of Hartford",
    166629: "University of Massachusetts-Amherst",
    183044: "University of New Hampshire-Main Campus",
    129941: "University of New Haven",
    217484: "University of Rhode Island",
    215929: "University of Scranton",
    231174: "University of Vermont",
}
ALL_UNITIDS = {FOCAL_UNITID, *PEER_UNITIDS}

SHORT_NAMES = {
    "Pennsylvania State University-Main Campus": "Penn State",
    "University of New Hampshire-Main Campus": "UNH",
    "Rutgers University-New Brunswick": "Rutgers–New Brunswick",
    "St. John's University-New York": "St. John's (NY)",
    "University of Massachusetts-Amherst": "UMass Amherst",
    "Central Connecticut State University": "Central CT State",
    "Southern Connecticut State University": "Southern CT State",
    "University of Connecticut": "UConn",
}

LATEST_COLUMNS = [
    "UNITID", "INSTNM", "CITY", "STABBR", "CONTROL", "UGDS", "GRADS", "ADM_RATE", "SAT_AVG",
    "RET_FT4", "C150_4", "C100_4", "C150_4_PELL", "C150_4_BLACK", "C150_4_HISP", "C150_4_WHITE",
    "NPT4_PRIV", "NPT4_PUB", "COSTT4_A", "PCTPELL", "MD_EARN_WNE_P10", "GRAD_DEBT_MDN", "STUFACR",
]
TREND_COLUMNS = [
    "UNITID", "INSTNM", "CONTROL", "UGDS", "ADM_RATE", "SAT_AVG", "RET_FT4", "C150_4",
    "NPT4_PRIV", "NPT4_PUB", "COSTT4_A", "PCTPELL", "MD_EARN_WNE_P10", "GRAD_DEBT_MDN",
]
NA_VALUES = ["NA", "NULL", "PrivacySuppressed", ""]
