#!/usr/bin/env python3
"""Check the linked English Preconquer heading in hub and member READMEs."""
import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCT = "https://goyodrive.com/product/preconquer/"
ICON = "https://raw.githubusercontent.com/preconquer/preconquer/main/assets/icon.png"
CREDIT = "Built with Preconquer"
LINK_TEXT = f'<img src="{ICON}" width="44" align="absmiddle" alt="Preconquer helm">&ensp; {CREDIT}'
HTML = f'<h3 align="center"><a href="{PRODUCT}">{LINK_TEXT}</a></h3>'
# The Markdown form fits a member's 3,000-character introduction budget.
MARKDOWN = f"### [{LINK_TEXT}]({PRODUCT})"


def check(name, text):
    if text.count(CREDIT) != 1 or "Preconquer로 만들었습니다" in text:
        raise ValueError(f"{name}: expected exactly one English credit")
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        lines = lines[lines.index("---", 1) + 1:]
    top = re.sub(r"<!--.*?(?:-->|$)", "", "\n".join(lines[:22]), flags=re.S)
    if top.count(ICON) != 1:
        raise ValueError(f"{name}: expected one public helm in the first 22 lines")
    if HTML in top.splitlines():
        return
    if MARKDOWN in top.splitlines():
        before = top.split(MARKDOWN)[0]
        if before.rfind('<div align="center">') > before.rfind("</div>"):
            return
    raise ValueError(f"{name}: expected a centered heading linking the 44px helm and spaced credit")


def check_ontology_anything():
    """Check the source behind the rendered GitHub heading against the hub format."""
    page = subprocess.check_output([
        "gh", "api", "repos/gogoymh/ontology-anything/readme",
        "-H", "Accept: application/vnd.github.raw+json",
    ]).decode("utf-8")
    check("Ontology Anything", page)
    banner = page.index("docs/assets/banner.gif")
    intro = page.index("Turn any data into a verified ontology")
    if not banner < page.index(HTML) < intro:
        raise ValueError("Ontology Anything: place the credit between the banner and introduction")
    print("Ontology Anything: OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ontology-anything", action="store_true", help="also check the live GitHub README")
    args = parser.parse_args()
    for filename in ("README.md", "README.ko.md"):
        page = (ROOT / filename).read_text(encoding="utf-8")
        check(filename, page)
        if not page.index("assets/yuniverse-banner.svg") < page.index(HTML) < page.index("English"):
            raise ValueError(f"{filename}: place the credit between the banner and language switch")
        print(f"{filename}: OK")
    if args.ontology_anything:
        check_ontology_anything()
