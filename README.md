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

File-relative links also work from dist/index.html. site.json controls identity. GitHub Actions validates the site for pushes, pull requests and manual dispatches. Only a successful push run for current main can deploy to Pages.

## Website presentation and checks

The site's green visual identity includes a local SVG favicon, system-aware light/dark appearance and a persistent manual override. The Records filter writes its text and outcome to the URL as `q` and `outcome`. The technical-report catalogue lists superseded editions by their exact titles. On each edition's landing page, the selectable plain citation and BibTeX refer to that edition. Historical versions retain their own content and link back to the latest record. Website presentation changes must never modify immutable scientific release files.

`related_sources.json` records verified shared sources and exact case-version locators for reciprocal links. Add a relationship only after corroborating source identity and checking each released case's locator. A new case version needs its own confirmed entry to display the relationship.

After changing presentation or navigation, build and check the complete site:

    python -m unittest discover -s tests -v
    python build.py build --out _site
    python verify_site.py _site
    node tests/browser_check.mjs

The last command is a local Chromium smoke test (Node.js with built-in WebSocket support, Chrome or Edge; set CHROME_PATH if needed). It tests desktop/tablet/mobile widths, system and manual themes, search and version history using the built public corpus. Optional --screenshots DIRECTORY saves visual inspection images. CI checks generated HTML, internal links, assets, anchors, metadata and sitemap consistency before deploying.

After deployment, run `node tests/browser_check.mjs --base-url https://at-face-value.github.io/ --expect-taxonomy` to exercise the same reader flows and check the public taxonomy.

## Discovery data

When a taxonomy is published, the Records page combines text search and outcome with topic or sector, evaluation type, issue mechanism and analysis context. Selected values within one facet are alternatives. Results must match every selected facet. Unselected facets keep all records, including those missing classifications. Whole queries that match a controlled topic alias can also retrieve records assigned to that topic. Clear **Include topic matches** for literal search. Filter links use `q`, `outcome`, `literal=1` for literal-only search, and repeatable `topic`, `evaluation`, `mechanism` and `context` parameters.

Public discovery metadata lives under `content/discovery/` outside the immutable release directories. Taxonomy assignments and source relationships use exact case-version keys such as `AFV-2026-001/v2`. A new release with no assignment is unclassified. When a version has a source inventory, it enumerates each distinct URL in its released source list once. Matched sources also carry public provenance. A matched source can include a verified archive link alongside the released URL. Shared work pages require checks in two or more distinct case families. Supporting and unresolved links cannot establish that relationship.

The source dataset's `baseline_commit` is the full public Git commit from which that inventory was taken. Check it against the source inventory at release. Later site builds can include newly released verification versions before source metadata is added.

The JSON includes schema and codebook versions, date and provenance where recorded, exact case URLs, current case URLs, matching report editions and release events. The Atom feed lists the public release events. Feed timestamps represent calendar dates at midnight UTC because the release records carry dates. [Discovery data](https://at-face-value.github.io/data/discovery.json), [JSON Schema](https://at-face-value.github.io/data/discovery.schema.json), [Source catalogue](https://at-face-value.github.io/works/).

## Release structure

A reviewed, explicitly released record lives at content/published/AFV-YYYY-NNN/v1/record.json. Later corrections use v2, v3, etc. manifest.json records the exact record SHA-256:

    {"record_sha256": "<sha256 of record.json bytes>"}

For optional approved technical-note PDFs, reproduction code, results and other supported text artifacts, place each file in the version directory and add an "artifacts" object mapping exact filenames to SHA-256 hashes. The builder verifies all declared files, rejects extra files, validates the record and exposes version-specific download links. The required record fields and outcome vocabulary are defined in build.py. Public versions are append-only; CI checks previous published history.

All notes and artifacts require source-grounded scientific review and a separate public-safety review, including visual PDF inspection and rights/privacy checks. Automated scanning is supplementary and does not guarantee no sensitive material (e.g. raster text). Never copy the entire private archive, unpublished leads or correspondence into this repository.

## Deployment

Build and test, commit reviewed public changes, then push to main. Pushes and pull requests require an ancestor event base. Pull requests compare published history against that base. Before deployment, the serialized production job checks published history against the latest active successful main deployment in the `github-pages` environment, then confirms that the deployment commit is still current remote main. Verify the deployment run and live URL, and keep a private deployment receipt. The project has standing authorization for independently validated, scientifically defensible, public-safe findings. Individual records still require their scientific and public-safety checks.

Manual dispatch runs validation without a deployment artifact. For a transient production failure, rerun the eligible push workflow while its SHA is still current main. If the production history check rejects a push, restore the exact published bytes from the trusted production baseline and make an authorized corrective push. A missing or inconsistent production baseline stops deployment. Check the GitHub Pages deployment record and live receipt before retrying. Local history validation uses `python build.py check-history --base <commit>`.

## Scholarly report contract

Follow the AFV private project's 00_Project/SCHOLARLY_PUBLISHING_POLICY.md when working from the canonical archive. In this public repository the executable contract is scholarly.py, build.py, verify_site.py and tests. Each manifest-bound technical_note.pdf and technical_note.tex generates its own source/PDF-verified scholarly landing page with complete visible abstract, actual report title and byline, first release date, report number, conventional references, suggested citation and six Highwire citation tags. The canonical landing is beside the original PDF, under records/AFV-YYYY-NNN/vN/. The technical-reports/ catalogue links to the current report. Do not reuse the audited paper's metadata as our own report attribution, change the existing collective byline, or assign the audited paper's DOI to our note.

Byte-identical note carry-forward retains one report identity. A different PDF requires a higher printed note edition; keep previous bytes and historical URLs and link the current case. Never edit immutable releases for presentation. Keep canonical links, sitemap, permissive robots, mobile/light/dark accessibility and favicon. Run tests, build and verify_site.py before every deployment, and verify live outputs. Technical eligibility is not confirmed Google Scholar inclusion.

Reader-facing downloads: show only the PDF, verification code, executed results and substantive supporting evidence/data, with concise single link labels. Preserve LaTeX and other typesetting artifacts in the immutable release tree for metadata/build verification, but exclude them from public download lists. Do not remove their historical bytes. Do not repeat filenames or routine file sizes. The build and regression checks enforce this distinction.

When an exact case version clears a scoped causal attribution analysis, give its public record a `causal_attribution` object. The `paragraphs` array contains reviewed plain text. An optional `comparison` array contains two-item arrays of label and value strings for a compact table. Include the relevant counterfactual, evidentiary limits and assumptions for any conditional calculation. Records without the field omit the section. Historical versions render only their own content. Do not add case-level causal results to scholarly metadata or to a separate catalogue.
