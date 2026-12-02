"""Inject the JSON datasets into the page template, producing a single self-contained HTML file.

Input : scripts/template.html, data/processed/data.json, data/processed/trend.json
Output: docs/index.html  (served by GitHub Pages)
"""
from config import ROOT, PROCESSED, DOCS


def main():
    tpl = (ROOT / "scripts" / "template.html").read_text()
    html = (tpl.replace("__DATA__", (PROCESSED / "data.json").read_text())
               .replace("__TREND__", (PROCESSED / "trend.json").read_text()))
    DOCS.mkdir(exist_ok=True)
    (DOCS / "index.html").write_text(html)
    print(f"Wrote {DOCS / 'index.html'} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
