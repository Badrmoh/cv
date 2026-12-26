#!/usr/bin/env python3
"""Build the GitHub Pages CV text page from the markdown RenderCV produces."""
from __future__ import annotations

import argparse
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "site" / "template.html"


def normalise(text: str) -> str:
    """RenderCV's markdown uses ' -- ' for the place separator; render it as an en dash."""
    return text.replace(" -- ", " – ")


def strip_contact_block(md_text: str) -> str:
    """Drop the title + contact list RenderCV prepends (the page header shows it)."""
    marker = "\n# Summary"
    i = md_text.find(marker)
    return md_text[i + 1 :] if i != -1 else md_text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown_file")
    parser.add_argument("--out", help="write the HTML page here")
    parser.add_argument("--md-out", help="write the normalised markdown here")
    args = parser.parse_args()

    if not args.out and not args.md_out:
        parser.error("pass --out and/or --md-out")

    md_text = normalise(Path(args.markdown_file).read_text(encoding="utf-8"))

    if args.md_out:
        md_out = Path(args.md_out)
        md_out.parent.mkdir(parents=True, exist_ok=True)
        md_out.write_text(md_text, encoding="utf-8")
        print(f"wrote {md_out}")

    if args.out:
        body = markdown.markdown(strip_contact_block(md_text), extensions=["extra", "sane_lists"])
        html = TEMPLATE.read_text(encoding="utf-8").replace("{{ content }}", body)
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print(f"wrote {out}")


if __name__ == "__main__":
    main()
