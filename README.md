# At Face Value (AFV)

Independent verification of economic evaluations.
*What was reported. What was checked. What follows.*

Website: https://at-face-value.github.io/

Sister initiative to As Stated, focused on cost-benefit, cost-effectiveness, cost-utility, cost-consequence and budget impact analyses, ROI/SROI and related economic claims. This repository contains public-safe website source and explicitly released records only, not the private research archive.

## Build

Python 3.12+; Poppler (pdftotext and pdfinfo) when releasing PDFs.

    python -m unittest discover -s tests -v
    python build.py check
    python build.py build
    python verify_live.py
    python -m http.server 8000 --directory dist

File-relative links also work from dist/index.html. site.json controls identity. GitHub Actions validates the site and deploys successful builds from main to Pages; pull requests test only.

## Release structure

A reviewed, explicitly released record lives at content/published/AFV-YYYY-NNN/v1/record.json. Later corrections use v2, v3, etc. manifest.json records the exact record SHA-256:

    {"record_sha256": "<sha256 of record.json bytes>"}

For optional approved technical-note PDFs, reproduction code, results and other supported text artifacts, place each file in the version directory and add an "artifacts" object mapping exact filenames to SHA-256 hashes. The builder verifies all declared files, rejects extra files, validates the record and exposes version-specific download links. The required record fields and outcome vocabulary are defined in build.py. Public versions are append-only; CI checks previous published history.

All notes and artifacts require source-grounded scientific review and a separate public-safety review, including visual PDF inspection and rights/privacy checks. Automated scanning is supplementary and does not guarantee no sensitive material (e.g. raster text). Never copy the entire private archive, unpublished leads or correspondence into this repository.

## Deployment

Build and test, commit reviewed public changes, then push to main. GitHub Actions verifies history, runs tests, builds and deploys through Pages. Verify the deployment run and live URL, and keep a private deployment receipt. The project has standing authorization for independently validated, scientifically defensible, public-safe findings; individual records still require their scientific and public-safety checks.
