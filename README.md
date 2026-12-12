# Benefit-Cost Review

Provisional name. A separate sister initiative to As Stated, focused on independent verification of published economic evaluations.

This repository is the website source, not the research archive. It intentionally contains no unpublished case dossiers, personal correspondence, original third-party papers, discovery reports, private registry, or credentials. The site builds only immutable, explicitly released records under content/published. There are no released cases yet.

## Local use

Requires Python 3.12+; no third-party Python dependencies.

    python -m unittest discover -s tests -v
    python build.py check
    python build.py build
    python -m http.server 8000 --directory dist

Open http://localhost:8000/ for a preview. File-relative links also work directly from dist/index.html. site.json controls the provisional project identity. The static site includes the case index, method, and about page.

## Release structure

Use content/published/CBA-NNN/v1/record.json and manifest.json for an expressly approved record. Later revisions use v2, v3, etc. The manifest contains {"record_sha256": "<sha256 of exact UTF-8 record bytes>"}. The builder rejects a missing or mismatched manifest, invalid path, unrecognized fields, unsafe text and unsupported URLs. Published versions are append-only; CI rejects changes/deletions of existing releases.

The schema in build.py requires identity, source citation, reported claim, reconstruction, checked scope, implications, limitations, outcome, source links, and release date. Optional publicly cleared evidence links, author-response summary, and formal-check scope are supported. Publish only an authorized public-safe projection of an investigated claim. A successful arithmetic check, a proof acceptance, or absence of an author response is not certification of a model. If a claim has materially changed, release a new version, retaining the prior one.

The builder currently supports text records and links to public evidence; support for packaging reviewed PDFs/code can be added at the first real release. Do not import the private archive to populate the website.

## Deployment

This is a private staging repository. GitHub Actions runs tests and builds the static site. No Pages deployment is enabled, and no named cases are released. After the owner selects the final name and launch policy, configure Pages and explicitly authorize the first publication. Rename or transfer this repo as appropriate then; no final brand or domain is assumed.

## Design

Small Python static builder, published-content channel, central configuration, versioned records and integrity checks: the same core architecture as As Stated, without its historical administrative machinery.

