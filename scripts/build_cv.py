#!/usr/bin/env python3
"""Render the CV with RenderCV.

Modes:
  public  renders without the phone number -> markdown only, for GitHub Pages
          (the PDF is never published publicly)
  full    injects the phone number from the CV_PHONE environment variable
          (a GitHub Actions secret) -> the PDF is pushed to GHCR as a private
          OCI artifact
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "cv.yaml"
OUTPUT_FILES = {
    "public": ("Badr_Ibrahim_CV.md",),
    "full": ("Badr_Ibrahim_CV.pdf", "Badr_Ibrahim_CV.md"),
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("public", "full"), default="public")
    parser.add_argument("--out", required=True, help="output directory")
    args = parser.parse_args()

    cv = yaml.safe_load(SOURCE.read_text(encoding="utf-8"))
    if "cv" not in cv or not isinstance(cv["cv"], dict):
        sys.exit(f"{SOURCE} has no 'cv' mapping")

    phone = os.environ.get("CV_PHONE", "").strip()

    if args.mode == "public":
        cv["cv"].pop("phone", None)
    elif not phone:
        sys.exit("CV_PHONE is not set - refusing to build the full CV without the phone number")
    else:
        cv["cv"]["phone"] = phone

    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        config = tmp_path / "cv.yaml"
        config.write_text(yaml.safe_dump(cv, allow_unicode=True, sort_keys=False), encoding="utf-8")

        subprocess.run(
            ["rendercv", "render", str(config), "--output-folder", str(tmp_path / "rendercv")],
            check=True,
        )

        rendered = tmp_path / "rendercv"
        for name in OUTPUT_FILES[args.mode]:
            src = rendered / name
            if src.exists():
                shutil.copy2(src, out / name)

    missing = [n for n in OUTPUT_FILES[args.mode] if not (out / n).exists()]
    if missing:
        sys.exit(f"RenderCV did not produce: {', '.join(missing)}")

    print(f"{args.mode} CV written to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
