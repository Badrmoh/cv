# CV

Public CV (phone number omitted): https://badrmoh.github.io/cv/
Machine-readable: https://badrmoh.github.io/cv/cv.md · https://badrmoh.github.io/cv/llms.txt

## Pipeline

`.github/workflows/cv.yml` runs on every push to `main`:

| Job | Output | Where |
| --- | --- | --- |
| `public` | CV rendered without the phone number | GitHub Pages |
| `full` | CV rendered with the phone number from the `CV_PHONE` secret | OCI artifact `ghcr.io/badrmoh/cv:latest` (private package) |

The full CV is never published on the Pages site - it only exists as a private
OCI artifact in the GitHub Container Registry.

Pull the full CV:

    oras pull ghcr.io/badrmoh/cv:latest

## Local rendering

    pip install "rendercv==2.8" pyyaml
    python scripts/build_cv.py --mode public --out build/public
    CV_PHONE="+49 ..." python scripts/build_cv.py --mode full --out build/full

## Repository layout

- `cv.yaml` - RenderCV source (no phone number)
- `scripts/build_cv.py` - renders the public or the full variant
- `site/` - GitHub Pages landing page, `llms.txt`
- `.github/workflows/cv.yml` - build and publish pipeline
