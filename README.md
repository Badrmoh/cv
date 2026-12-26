# CV

Public CV (phone number omitted): https://badrmoh.github.io/cv/
Machine-readable: https://badrmoh.github.io/cv/cv.md · https://badrmoh.github.io/cv/llms.txt

## Pipeline

`.github/workflows/cv.yml` runs on every push to `main`: it renders `cv.yaml`
without the phone number and deploys the result to GitHub Pages.

The full CV (with phone number) is rendered in the private repository
[`Badrmoh/cv-private`](https://github.com/Badrmoh/cv-private) — with the phone
number coming from a repository secret — and pushed as a **private** OCI
artifact:

    oras pull ghcr.io/badrmoh/cv-private:latest

(GHCR packages attached to a public repository are public; keeping the full
CV in a private repository keeps the package private.)

## Local rendering

    pip install "rendercv[full]==2.8" pyyaml
    python scripts/build_cv.py --mode public --out build/public
    CV_PHONE="+49 ..." python scripts/build_cv.py --mode full --out build/full

## Repository layout

- `cv.yaml` - RenderCV source (no phone number)
- `scripts/build_cv.py` - renders the public or the full variant
- `site/` - GitHub Pages landing page, `llms.txt`
- `.github/workflows/cv.yml` - build and publish pipeline
