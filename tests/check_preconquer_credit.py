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
HELM = f'<img src="{ICON}" width="44" align="absmiddle" alt="Preconquer helm">'
# Linking even the space after the image extends GitHub's underline to the helm.
HTML = (f'<h3 align="center"><a href="{PRODUCT}">{HELM}</a>&ensp; '
        f'Built with <a href="{PRODUCT}">Preconquer</a></h3>')
# The Markdown form fits a member's 3,000-character introduction budget.
MARKDOWN = f"### [{HELM}][pc]&ensp; Built with [Preconquer][pc]"


def check(name, text):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        lines = lines[lines.index("---", 1) + 1:]
    # Ignore comments without moving a later heading into the first 22 lines.
    body = re.sub(r"<!--.*?(?:-->|$)", lambda m: "\n" * m[0].count("\n"),
                  "\n".join(lines), flags=re.S)
    visible = re.sub(r"<[^>\n]+>", "", body).replace("[Preconquer]", "Preconquer")
    if visible.count(CREDIT) != 1 or "Preconquer로 만들었습니다" in visible:
        raise ValueError(f"{name}: expected exactly one English credit")
    lines = body.splitlines()
    top = lines[:22]
    if sum(line.count(ICON) for line in top) != 1:
        raise ValueError(f"{name}: expected one public helm in the first 22 lines")
    if HTML in top:
        return
    if MARKDOWN in top:
        if body.lower().count("[pc]:") != 1 or f"[pc]: {PRODUCT}" not in lines:
            raise ValueError(f"{name}: expected one Preconquer product link definition")
        before = "\n".join(top[:top.index(MARKDOWN)])
        if before.rfind('<div align="center">') > before.rfind("</div>"):
            return
    raise ValueError(f"{name}: link only the 44px helm and product name in the centered heading")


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
