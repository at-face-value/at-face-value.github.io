"""Static, dependency-free website for scoped economic-evaluation checks."""
from pathlib import Path
from datetime import date
import argparse, hashlib, html, json, re, shutil, subprocess
from urllib.parse import urlparse
import replies
import browse
import discovery
import scholarly

ROOT=Path(__file__).resolve().parent
REQUIRED={"id","version","title","work","release_date","outcome","claim","reported_result","reconstruction","scope","implications","limitations","sources"}
OPTIONAL={"evidence","author_response","formal_check","causal_attribution"}
OUTCOMES={
    "clarified":"Clarified",
    "reproduced":"Reproduced within scope",
    "numerical_discrepancy":"Numerical discrepancy",
    "accounting_discrepancy":"Accounting discrepancy",
    "source_discrepancy":"Source discrepancy",
    "method_discrepancy":"Method discrepancy",
    "conditional_incompatibility":"Conditional incompatibility",
    "methodological_sensitivity":"Methodological sensitivity",
    "insufficient_information":"Insufficient information",
    "corrected":"Corrected / superseded",
    "refuted":"Previous finding refuted"
}
UNSAFE=re.compile(r"(?i)(?:(?<![A-Za-z0-9])[A-Z]:[\\/]|/mnt/data/|/home/oai/|/workspace/scratch/|selective sync conflict|Agent Secrets|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})")
def read_json(p):return json.loads(p.read_text(encoding="utf-8"))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def validate_text(s):
    if not isinstance(s,str) or not s.strip() or UNSAFE.search(s):
        raise ValueError("Invalid or private-looking text")
def validate_links(links,required=False):
    if not isinstance(links,list) or (required and not links):raise ValueError("Expected public source links")
    for item in links:
        if not isinstance(item,dict) or set(item)!={"label","url"}:raise ValueError("Invalid link fields")
        validate_text(item["label"]); validate_text(item["url"])
        u=urlparse(item["url"])
        if u.scheme!="https" or not u.hostname or u.username or u.password or u.hostname in {"localhost","127.0.0.1"}:
            raise ValueError("Only public HTTPS evidence links allowed")
def validate_attribution(section):
    if not isinstance(section,dict) or "paragraphs" not in section or set(section)-{"paragraphs","comparison","signposts","caption"}:
        raise ValueError("Invalid causal attribution fields")
    paragraphs=section["paragraphs"]
    if not isinstance(paragraphs,list) or not paragraphs:
        raise ValueError("Causal attribution needs at least one paragraph")
    for text in paragraphs:
        validate_text(text)
    if "signposts" in section:
        labels=section["signposts"]
        if not isinstance(labels,list) or len(labels)!=len(paragraphs) or len(labels)<2:
            raise ValueError("Each paragraph needs a signpost, including the final implication")
        for label in labels:
            validate_text(label)
    if "caption" in section:
        if "comparison" not in section:
            raise ValueError("A comparison caption requires a table")
        validate_text(section["caption"])
    if "comparison" in section:
        rows=section["comparison"]
        if not isinstance(rows,list) or not rows:
            raise ValueError("Expected causal attribution comparison rows")
        for row in rows:
            if not isinstance(row,list) or len(row)!=2:
                raise ValueError("Expected a comparison label and value")
            for text in row:
                validate_text(text)

def validate_record(r,cid,version):
    if not isinstance(r,dict) or not REQUIRED<=set(r) or set(r)-REQUIRED-OPTIONAL:
        raise ValueError("Unexpected or missing record fields")
    if r["id"]!=cid or type(r["version"]) is not int or r["version"]!=version:raise ValueError("Record identity mismatch")
    if r["outcome"] not in OUTCOMES:raise ValueError("Unknown outcome")
    date.fromisoformat(r["release_date"])
    for key in REQUIRED-{"id","version","sources","outcome"}:validate_text(r[key])
    for key in {"author_response","formal_check"}&set(r):validate_text(r[key])
    validate_links(r["sources"],required=True)
    validate_links(r.get("evidence",[]))
    if "causal_attribution" in r:
        validate_attribution(r["causal_attribution"])
def validate_artifact(p):
    if p.is_symlink() or not p.is_file():
        raise ValueError("Invalid release artifact")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", p.name):
        raise ValueError("Invalid artifact filename")
    if p.suffix.lower() == ".pdf":
        if not p.read_bytes().startswith(b"%PDF-"):
            raise ValueError("Not a PDF")
        # Supplement the mandatory visual/public-safe review with automated text and metadata checks.
        for cmd in (["pdftotext", "-layout", str(p), "-"], ["pdfinfo", "-meta", str(p)], ["pdfinfo", str(p)]):
            output=subprocess.check_output(cmd, encoding="utf-8", errors="replace")
            if UNSAFE.search(output):
                raise ValueError("Private-looking PDF content")
    elif p.suffix.lower() in {".py",".r",".lean",".txt",".md",".tex",".sty",".csv",".json"}:
        if UNSAFE.search(p.read_text(encoding="utf-8-sig")):
            raise ValueError("Private-looking artifact content")
    else:
        raise ValueError("Unsupported release artifact type")

def read_releases(channel):
    result={}
    for case in sorted(channel.iterdir()):
        if case.name==".gitkeep" and case.is_file():continue
        if not case.is_dir() or case.is_symlink() or not re.fullmatch(r"AFV-\d{4}-\d{3,}",case.name):
            raise ValueError(f"Unexpected published path: {case.name}")
        versions=[]
        for d in case.iterdir():
            if not d.is_dir() or d.is_symlink() or not re.fullmatch(r"v[1-9]\d*",d.name):raise ValueError("Invalid version directory")
            version=int(d.name[1:])
            if any(not p.is_file() or p.is_symlink() for p in d.iterdir()):raise ValueError("Invalid release file")
            record=d/"record.json"; manifest=read_json(d/"manifest.json")
            if not isinstance(manifest,dict) or set(manifest)-{"record_sha256","artifacts"} or manifest.get("record_sha256")!=sha(record):
                raise ValueError("Release manifest mismatch")
            artifacts=manifest.get("artifacts",{})
            if not isinstance(artifacts,dict) or set(artifacts)&{"record.json","manifest.json"}:
                raise ValueError("Invalid artifact manifest")
            if {p.name for p in d.iterdir()}!={"record.json","manifest.json"}|set(artifacts):
                raise ValueError("Unexpected release contents")
            artifact_paths=[]
            for name,digest in sorted(artifacts.items()):
                f=d/name
                if f.parent!=d or not f.is_file() or sha(f)!=digest:
                    raise ValueError("Artifact manifest mismatch")
                validate_artifact(f)
                artifact_paths.append(f)
            r=read_json(record);validate_record(r,case.name,version)
            r["_artifact_paths"]=artifact_paths
            r["_record_digest"]=manifest["record_sha256"]
            versions.append(r)
        versions.sort(key=lambda r:r["version"])
        if not versions or [r["version"] for r in versions]!=list(range(1,len(versions)+1)):
            raise ValueError("Missing release versions")
        result[case.name]=versions
    return result
def esc(s):return html.escape(str(s),quote=True)
def paragraph(s):return "<p>"+esc(s)+"</p>"
def links(items):
    return "<ul>"+"".join(f'<li><a href="{esc(x["url"])}">{esc(x["label"])}</a></li>' for x in items)+"</ul>"
def page(config, title, body, base="", *, active="", canonical_path="", description="", historical=False, page_class="", citation=None):
    name=esc(config["name"])
    desc=esc(description or config["descriptor"])
    full_title=f'{config["name"]} | {config["descriptor"].rstrip(".")}' if active=="home" else f'{title} | {config["name"]}'
    nav="".join(f'<a href="{base}{url}"'+(' aria-current="page"' if active==key else "")+f'>{label}</a>'
                for key,url,label in [("records","records.html","Records"),("collections","collections.html","Collections"),("publications","publications.html","Publications"),("notes","technical-reports/index.html","Technical reports"),("methodology","methodology.html","Methodology"),("about","about.html","About")])
    canonical=config.get("base_url","").rstrip("/")+"/"+canonical_path if config.get("base_url") else ""
    metadata=f'<link rel="canonical" href="{esc(canonical)}">\n<meta property="og:url" content="{esc(canonical)}">' if canonical else ""
    robots='<meta name="robots" content="noindex,follow">' if historical else ""
    scholarly_meta="\n".join(f'<meta name="{esc(key)}" content="{esc(value)}">' for key,value in (citation or {}).items())
    repo=f' · <a href="{esc(config["repository_url"])}">Source</a>' if config.get("repository_url") else ""
    brand=f'<img class="brand-mark" src="{base}static/favicon.svg" width="28" height="28" alt="" aria-hidden="true"><span>{name}</span>'
    feed='\n<link rel="alternate" type="application/atom+xml" title="At Face Value updates" href="feed.xml">' if active=="updates" else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{esc(full_title)}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{desc}">
{metadata}
{robots}
{scholarly_meta}{feed}
<link rel="icon" href="{base}static/favicon.svg" type="image/svg+xml">
<script src="{base}static/theme.js"></script>
<link rel="stylesheet" href="{base}static/style.css">
{f'<link rel="stylesheet" href="{base}static/register.css">' if page_class=="record-page" else ""}
{f'<link rel="stylesheet" href="{base}static/research.css">' if page_class=="research-page" else ""}
</head>
<body class="{esc(page_class)}">
<a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="wrap mast-in">
<a class="wordmark" href="{base}index.html">{brand}</a>
<nav aria-label="Main navigation">{nav}</nav>
<label class="appearance" id="appearance-control" hidden><span>Appearance</span><select id="theme-select" aria-label="Appearance"><option value="system">System</option><option value="light">Light</option><option value="dark">Dark</option></select></label>
</div></header>
<main id="main" class="wrap {esc(page_class)}">{body}</main>
<footer class="foot"><div class="wrap foot-in">
<div><a class="wordmark foot-brand" href="{base}index.html">{brand}</a><p>{esc(config['descriptor'])}</p><p class="foot-tag">{esc(config.get('tagline',''))}</p></div>
<div><p>Independent research using AI-assisted investigation and reproducible economic checks. Findings are limited to the stated scope.</p><p><a href="{base}methodology.html">Methodology</a> · <a href="{base}about.html#contact">Contact and corrections</a>{repo}</p></div>
<div><p>Sister initiative to <a href="https://as-stated.github.io/">As Stated</a>.</p><p class="muted">Public records are versioned. Targeted discovery is not a representative sample.</p></div>
</div></footer>
</body></html>"""


ARTIFACT_LABELS={
    "technical_note.pdf":"Technical note (PDF)",
    "reproduce.py":"Verification code (Python)",
    "reproduce.R":"Verification code (R)",
    "results.txt":"Executed results",
}

# Typesetting artifacts are preserved in immutable releases and remain
# available in the repository, but are not reader-facing verification material.
PRODUCTION_SUFFIXES={".tex",".sty",".cls",".bib"}


def reader_artifacts(r):
    return sorted(
        (f for f in r.get("_artifact_paths",[]) if f.suffix.lower() not in PRODUCTION_SUFFIXES),
        key=lambda f:(f.name!="technical_note.pdf",f.name not in {"reproduce.py","reproduce.R","results.txt"},f.name),
    )


def has_attribution(r):
    return "causal_attribution" in r


def outcome_label(r):
    return f'<p class="outcome" data-kind="{esc(r["outcome"])}"><span class="outcome-mark" aria-hidden="true"></span>{esc(OUTCOMES[r["outcome"]])}</p>'


def pdf_artifact(r):
    return next((f for f in r.get("_artifact_paths",[]) if f.name=="technical_note.pdf"),None)


def artifact_link(r,f,prefix=""):
    return f'<a href="{prefix}v{r["version"]}/{esc(f.name)}">{esc(ARTIFACT_LABELS.get(f.name,f.name))}</a>'


def related_cases(records, source_groups):
    """Build reciprocal links only from curated, version-specific source matches."""
    views = {(cid, r["version"]): r for cid, versions in records.items() for r in versions}
    related = {}
    for group in source_groups:
        source = {k:group[k] for k in ("url", "label")}
        validate_links([source])
        members = {}
        for case in group["cases"]:
            key = (case["id"], case["version"])
            member = views.get(key)
            if not member or key in members or source["url"] not in {item["url"] for item in member["sources"]}:
                raise ValueError(f"Invalid shared-source relationship for {key}")
            validate_text(case["locator"])
            target = "index.html" if member is records[case["id"]][-1] else f'v{case["version"]}.html'
            members[key] = (f'<a href="../{esc(case["id"])}/{target}">{esc(member["title"])}</a>'
                            f'<br><span class="small">{esc(case["locator"])}</span>')
        if len({case_id for case_id, _ in members}) < 2:
            raise ValueError("A shared source needs two verification records")
        for key in members:
            other_cases = {other[0]: link for other, link in sorted(members.items()) if other[0] != key[0]}
            siblings = "".join(f'<li>{link}</li>' for link in other_cases.values())
            related.setdefault(key, []).append((source, siblings))
    return related


def attribution_section(section):
    parts=['<section class="record-section" aria-labelledby="causal-attribution">',
           '<h2 id="causal-attribution">Causal attribution</h2>']
    labels=section.get("signposts")
    if labels:
        signed=[f'<p><strong>{esc(label)}.</strong> {esc(body)}</p>'
                for label,body in zip(labels,section["paragraphs"])]
        parts.extend(signed[:-1])
    if "comparison" in section:
        caption=esc(section.get("caption","Comparison under the stated assumptions"))
        parts.append(f'<table class="attribution-comparison"><caption>{caption}</caption>'
                     '<thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead><tbody>')
        for label,value in section["comparison"]:
            parts.append(f'<tr><th scope="row">{esc(label)}</th><td>{esc(value)}</td></tr>')
        parts.append('</tbody></table>')
    if labels:
        parts.append(signed[-1])
    else:
        parts.extend(paragraph(text) for text in section["paragraphs"])
    parts.append('</section>')
    return "".join(parts)

REPLY_SECTIONS = [("claim","Claim under review"),("reported_result","Reported result"),
                  ("reconstruction","Independent reconstruction"),("scope","What was checked"),
                  ("implications","Economic implications"),("limitations","What remains unresolved"),
                  ("formal_check","Formal verification")]


def record_body(r,versions,*,statements=(),version_page=False,report=None,related=(),classification="",work_sources="",timeline=None):
    latest=versions[-1]
    parts=['<p class="back-link"><a href="../../records.html">All verification records</a></p>']
    if r["version"]!=latest["version"]:
        parts.append(f'<aside class="history-notice"><strong>Historical version.</strong> This record was superseded by version {latest["version"]}. <a href="index.html">Read the latest record</a>.</aside>')
    parts.extend([f'<div class="eyebrow">{esc(r["id"])} · Version {r["version"]} · <time datetime="{esc(r["release_date"])}">{esc(r["release_date"])}</time></div>',
                  f'<h1>{esc(r["title"])}</h1>',f'<p class="work">{esc(r["work"])}</p>',outcome_label(r)])
    pdf=pdf_artifact(r)
    parts.append('<div class="record-actions">')
    if pdf:
        parts.append(f'<a class="action" href="v{r["version"]}/{esc(pdf.name)}">Read technical note (PDF)</a>')
    parts.append('<a class="quiet-link" href="#sources">Sources</a><a class="quiet-link" href="#materials">Downloads</a><a class="quiet-link" href="#author-response">Right of reply</a></div>')
    if report:
        parts.append(f'<p class="small"><a href="v{report["case_version"]}/index.html">Scholarly report, abstract and suggested citation</a></p>')
    parts.append('<div class="record-sections">')
    for key,label in REPLY_SECTIONS:
        if key=="limitations" and has_attribution(r):
            parts.append(attribution_section(r["causal_attribution"]))
        if key in r:
            parts.extend([f'<section class="record-section"><h2 id="{key.replace("_","-")}">{label}</h2>',paragraph(r[key]),'</section>'])
    parts.append(classification)
    parts.extend(['<section class="record-section"><h2 id="sources">Sources</h2>',links(r["sources"]),'</section>'])
    parts.append(work_sources)
    if related:
        parts.append('<section class="record-section"><h2 id="related-records">Other checks of the same source</h2>')
        for source, siblings in related:
            parts.append(f'<p><a href="{esc(source["url"])}">{esc(source["label"])}</a></p><ul>{siblings}</ul>')
        parts.append('</section>')
    if r.get("evidence"):
        parts.extend(['<section class="record-section"><h2>Supporting evidence</h2>',links(r["evidence"]),'</section>'])
    files=reader_artifacts(r)
    parts.append('<section class="record-section"><h2 id="materials">Downloads</h2>')
    if files:
        parts.append('<ul class="downloads">'+
                     "".join(f'<li>{artifact_link(r,f)}</li>' for f in files)+'</ul>')
    else:
        parts.append('<p class="small">No verification materials are available for this version.</p>')
    parts.append('</section>')
    parts.append(replies.section(r,statements,versions))
    parts.append('<section class="record-section"><h2 id="versions">Version history</h2><ul class="versions">')
    for release in reversed(versions):
        number=release["version"]
        date=esc(release["release_date"])
        parts.append(f'<li><a href="v{number}.html">v{number}</a> · <time datetime="{date}">{date}</time>')
        if number==latest["version"]:
            parts.append(' <span class="version-note">Current release</span>')
        if version_page and number==r["version"]:
            parts.append(' <span class="version-note">Viewing</span>')
        event=(timeline or {}).get(discovery.case_key(release))
        if number==1:
            parts.append(' · Original assessment.')
        elif event:
            parts.append(f' · {esc(event["summary"])}')
            if event["kind"]=="report_revision" and "report_path" in event:
                report_href=event["report_path"].split("/")[-2]+"/index.html"
                parts.append(f' <a href="{report_href}">Report edition {esc(event["report_edition"])}</a>')
        parts.append('</li>')
    parts.append('</ul></section></div>')
    return "".join(parts)


def record_summary(r,*,search=False,related=(),taxonomy=None,works=()):
    cid=esc(r["id"])
    attrs=f' data-outcome="{esc(r["outcome"])}"'
    badge=""
    if has_attribution(r):
        attrs+=' data-causal="1"'
        badge=f'<a class="causal-badge" href="records/{cid}/index.html#causal-attribution">Causal attribution</a>'
    if search:
        attrs+=f' data-case-version="{esc(discovery.case_key(r))}"'
        fields=[str(r[k]) for k in sorted(REQUIRED) if k!="sources"]
        fields.extend(item["label"]+" "+item["url"] for item in r["sources"])
        fields.extend(source["label"] for source, _ in related)
        fields.extend(identifier["value"] for work in works for identifier in work["identifiers"])
        fields.extend([r.get("author_response",""),r.get("formal_check",""),OUTCOMES[r["outcome"]]])
        if has_attribution(r):
            attribution=r["causal_attribution"]
            fields.extend(["Causal attribution", *attribution["paragraphs"]])
            fields.extend(attribution.get("signposts",[]))
            if "caption" in attribution:fields.append(attribution["caption"])
            for row in attribution.get("comparison",[]):
                fields.extend(row)
        attrs+=f' data-search="{esc(" ".join(fields))}"'
        for axis, values in (taxonomy or {}).items():
            if values:
                attrs+=f' data-{axis}="{esc(" ".join(values))}"'
    pdf=pdf_artifact(r)
    download=f'<a class="quiet-link" href="records/{cid}/v{r["version"]}/{esc(pdf.name)}">Technical note (PDF)</a>' if pdf else ""
    return (f'<article class="record"{attrs}><div class="eyebrow">{cid} · v{r["version"]} · <time datetime="{esc(r["release_date"])}">{esc(r["release_date"])}</time></div>'
            f'<h2><a href="records/{cid}/index.html">{esc(r["title"])}</a></h2><p class="work">{esc(r["work"])}</p>'
            +'<div class="record-labels">'+outcome_label(r)+badge+'</div>'+paragraph(r["scope"])+download+'</article>')

def report_body(report, family, current, config):
    """A single article landing page, not another scientific case record."""
    cid=report["id"]
    edition=report["printed_version"]
    absolute=config["base_url"].rstrip("/")+"/"+report["path"]
    citation=f'{report["author"]} ({report["publication_date"][:4]}). {report["title"]}. Technical report {cid}, version {edition}. {absolute}'
    old=report["sha256"]!=family["current"]["sha256"]
    status=(f'<aside class="history-notice"><strong>Superseded report edition.</strong> '
            f'<a href="../v{family["current"]["case_version"]}/index.html">Read the current technical report</a>.</aside>') if old else ""
    history="".join(f'<li><a href="../v{other["case_version"]}/index.html">{esc(other["title"])}</a>'
                    f' · Version {esc(other["printed_version"])} · {esc(other["publication_date"])}'
                    + (' · Superseded' if other!=family["current"] else ' · Current')+'</li>'
                    for other in family["editions"] if other!=report)
    return (f'<p class="back-link"><a href="../../../technical-reports/index.html">All technical reports</a></p>{status}'
            f'<div class="eyebrow">Technical report · {esc(cid)}</div>'
            f'<h1 id="report-title">{esc(report["title"])}</h1>'
            f'<p class="report-author" id="report-author">{esc(report["author"])}</p>'
            f'<p class="small muted">Published <time datetime="{esc(report["publication_date"])}">{esc(report["publication_date"])}</time> · Report version {esc(edition)} · {report["pages"]} pages</p>'
            '<section class="report-abstract"><h2>Abstract</h2>'
            f'<p id="report-abstract">{esc(report["abstract"])}</p></section>'
            f'<div class="record-actions"><a class="action" href="{esc(report["pdf_name"])}">Read the full-text PDF</a>'
            f'<a class="quiet-link" href="../index.html">Current verification record</a></div>'
            f'<p class="small muted">The note was issued on {esc(report["printed_date"])}. The scientific record is currently version {current["version"]}, dated {esc(current["release_date"])}. '
            'Read the current record for any subsequent author responses, corrections or changes to scope.</p>'
            '<section class="record-section"><h2 id="citation-heading">Cite this technical report</h2>'
            f'<textarea class="citation-text" id="report-citation" aria-labelledby="citation-heading" rows="5" readonly>{esc(citation)}</textarea>'
            '<div class="citation-actions"><button type="button" class="outline-action" data-copy="report-citation" hidden>Copy citation</button>'
            '<span class="small" role="status"></span></div>'
            '<details class="report-bibtex"><summary id="bibtex-heading">BibTeX</summary>'
            f'<textarea class="citation-text" id="report-bibtex" aria-labelledby="bibtex-heading" rows="12" readonly>{esc(scholarly.bibtex(report,config))}</textarea>'
            '<div class="citation-actions"><button type="button" class="outline-action" data-copy="report-bibtex" hidden>Copy BibTeX</button>'
            '<span class="small" role="status"></span></div></details>'
            '<script src="../../../static/citation.js" defer></script></section>'
            '<section class="record-section"><h2>References</h2><ol id="report-references">'+
            "".join(f'<li>{esc(ref)}</li>' for ref in report["references"])+'</ol></section>'
            '<section class="record-section"><h2>Scope and disclosure</h2><p>Independent, AI-assisted research. This is a technical report, not a journal article. '
            'The note records a scoped check, not certification of an entire evaluation. '
            f'<a href="../v{report["case_version"]}.html">Case record accompanying this report</a> · '
            f'<a href="../v{report["case_version"]}.html#materials">Verification materials</a>.</p></section>'+
            ('<details class="report-bibtex" id="report-editions"><summary>Other report editions</summary><ul>'+history+'</ul></details>' if history else ""))



def build(out,config,records,css,source_groups=(),discovery_data=None):
    statements=replies.validate(read_json(ROOT/"content"/"replies.json"),records)
    reports,report_versions=scholarly.collect_reports(records)
    shared=related_cases(records,source_groups)
    data=discovery_data or {"facets": {}, "assignments": {}, "taxonomy": None, "work_data": None, "updates": {}}
    facets,assignments=data["facets"],data["assignments"]
    work_data=data["work_data"] or {"cases": {}, "works": {}}
    source_cases,works=work_data["cases"],work_data["works"]
    memberships=browse.work_groups(work_data)
    checked_works=browse.work_groups(work_data,checked_only=True)
    work_pages={slug for slug,group in checked_works.items() if len({key.split("/")[0] for key in group})>1}
    timeline=discovery.events(records,report_versions,data["updates"]) if discovery_data else {}
    versions_by_key={discovery.case_key(r): dict(r,is_current=r is family[-1]) for family in records.values() for r in family}
    show_updates=bool(timeline and config.get("base_url"))
    if reports and not config.get("base_url"):
        raise ValueError("Scholarly reports require a public base URL")
    # Only replace a dedicated generated output tree.
    if out.exists():
        if not ((out/".generated-afv").is_file() or (out/".generated-bcr").is_file()):
            raise ValueError("Refusing to replace non-generated output")
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out/".generated-afv").write_text("generated output\n",encoding="utf-8")
    (out/"static").mkdir()
    shutil.copy2(css,out/"static"/"style.css")
    for asset in ("filter.js","theme.js","citation.js","favicon.svg","statement.js","reply.js","register.js","register.css"):
        shutil.copy2(ROOT/"static"/asset,out/"static"/asset)
    index_paths=[]
    def write(path,title,body,base="",**kwargs):
        p=out/path
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(page(config,title,body,base,**kwargs),encoding="utf-8")
        if not kwargs.get("historical") and "canonical_path" in kwargs:
            index_paths.append(kwargs["canonical_path"])

    # Only the reviewed register snapshot and public page fragments enter this build.
    research=ROOT/"research"
    (out/"data").mkdir(exist_ok=True)
    for asset in ("uk.csv","uk.json"):
        shutil.copy2(research/asset,out/"data"/asset)
    for asset in ("research.css","collection.js"):
        shutil.copy2(ROOT/"static"/asset,out/"static"/asset)
    rows=json.loads((research/"uk.json").read_text(encoding="utf-8"))
    assert len(rows)==len({r["id"] for r in rows})==701
    assert len({r["text_group"] for r in rows if r["text_group"]})==481
    for slug in ("collections","publications"):
        body=(research/(slug+".html")).read_text(encoding="utf-8")
        if slug=="collections":
            catalogue_json=json.dumps(rows).replace("<",r"\u003c")
            body+=f'<script type="application/json" id="catalogue">{catalogue_json}</script><script src="static/collection.js"></script>'
        write(slug+".html",slug.title(),body,active=slug,canonical_path=slug+".html",page_class="research-page")

    latest=sorted((v[-1] for v in records.values()),key=lambda r:(r["release_date"],r["id"]),reverse=True)
    count=len(latest)
    notes=[r for r in latest if r["id"] in reports]
    tally="".join(f'<li><span>{esc(label)}</span><strong>{sum(r["outcome"]==key for r in latest)}</strong></li>'
                  for key,label in OUTCOMES.items() if any(r["outcome"]==key for r in latest))
    causal_count=sum(map(has_attribution,latest))
    causal_panel=('<section class="causal-panel"><h2>Causal attribution</h2>'
                  '<p>Does the evidence support the costs and benefits attributed to the intervention? '
                  'These records examine that question across the outcomes above.</p>'
                  f'<a href="records.html?causal=1">Explore {causal_count} {"records" if causal_count!=1 else "record"} with causal attribution findings</a></section>') if causal_count else ""
    causal_filter=(f'<label class="topic-mode causal-filter"><input type="checkbox" id="record-causal"> '
                   f'With causal attribution ({causal_count})</label>') if causal_count else ""
    overview=(f'<aside class="hero-aside" aria-label="Published research"><p class="eyebrow">Published research</p>'
              f'<p class="tally-title"><strong>{count}</strong> verification {"records" if count!=1 else "record"}</p>'
              f'<p class="muted">{len(notes)} with downloadable technical notes</p><ul class="tally">{tally}</ul>{causal_panel}'
              '<p class="small muted">Evaluations are chosen deliberately. These are counts of public records, not estimates of error prevalence or counts of distinct papers.</p></aside>') if latest else ""
    home=('<section class="hero"><div class="hero-copy"><div class="eyebrow">Independent research initiative</div>'
          f'<h1>{esc(config["descriptor"])}</h1><p class="lead">{esc(config["tagline"])}</p>'
          '<p id="discovery-coverage">On 26 December 2026, we screened <strong>1,067 evaluation families</strong> and checked claims in depth in <strong>581</strong> of them. <a href="methodology.html#search-scale">How we count</a></p>'
          '<p>We use AI to check economic evaluations. We reproduce calculations, test economic reasoning and, where relevant, examine whether the evidence supports the costs and benefits attributed to an intervention. AI can misread sources or overstate the impact of an error. We welcome corrections and collaboration. We raise findings only with authors or responsible project teams, never with journals or editors.</p>'
          '<div class="hero-actions"><a class="action" href="records.html">Explore verification records</a><a class="outline-action" href="technical-reports/index.html">Technical reports</a></div>'
          '<p class="small muted"><a href="methodology.html">How we verify claims</a> · <a href="about.html#contact">Request a verification or submit a correction</a></p></div>'+overview+'</section>')
    if latest:
        home+=('<section class="home-section"><div class="section-heading"><h2>Recent verification records</h2>'
               f'<a href="records.html">All {count} records</a></div>'+''.join(record_summary(r) for r in latest[:4])
               + ('<p><a href="updates/index.html">Release and revision updates</a></p>' if show_updates else "")+'</section>')
    else:
        home+='<section class="home-section"><h2>Project in development</h2><p>No public verification records have been released.</p></section>'
    home+=('<section class="home-section"><div class="section-heading"><h2>Our approach</h2><a href="methodology.html">Methodology</a></div>'
           '<div class="approach-grid"><div><h3>What was reported</h3><p>Identify the exact published claim, source version, inputs and assumptions.</p></div>'
           '<div><h3>What was checked</h3><p>Independently reconstruct or bound the specified result, testing plausible reconciliations.</p></div>'
           '<div><h3>What follows</h3><p>Explain the result, its economic significance and its limitations. Preserve corrections and earlier versions.</p></div></div>'
           '<p class="muted">A reproduced calculation does not establish causal validity or certify an entire evaluation.</p></section>')
    write("index.html","Home",home,active="home",canonical_path="",page_class="home")

    def discovery_sections(record):
        key=discovery.case_key(record)
        return {
            "classification": browse.case_facets(facets,assignments.get(key,{})),
            "work_sources": browse.case_sources(source_cases.get(key,()),works,work_pages),
            "timeline": timeline,
        }

    for cid,versions in records.items():
        r=versions[-1]
        canonical=f"records/{cid}/"
        for v in versions:
            key=(cid,v["version"])
            write(f'records/{cid}/v{v["version"]}.html',v["title"],record_body(v,versions,version_page=True,statements=statements,report=report_versions.get(key),related=shared.get(key,()),**discovery_sections(v)),"../../",
                  active="records",canonical_path=canonical,description=v["scope"],historical=True,page_class="record-page")
            if v.get("_artifact_paths"):
                artifact_dir=out/"records"/cid/f'v{v["version"]}'
                artifact_dir.mkdir(parents=True,exist_ok=True)
                for f in v["_artifact_paths"]:
                    shutil.copy2(f,artifact_dir/f.name)
        key=(cid,r["version"])
        write(f"records/{cid}/index.html",r["title"],record_body(r,versions,statements=statements,report=report_versions.get(key),related=shared.get(key,()),**discovery_sections(r)),"../../",
              active="records",canonical_path=canonical,description=r["scope"],page_class="record-page")
        if cid in reports:
            family=reports[cid]
            for report in family["editions"]:
                historical=report["sha256"]!=family["current"]["sha256"]
                write(report["path"]+"index.html",report["title"],report_body(report,family,r,config),"../../../",
                      active="notes",canonical_path=report["path"],description=report["abstract"],historical=historical,
                      page_class="prose report-page",citation=scholarly.citation_tags(report,config))

    rows=[]
    for r in latest:
        key=discovery.case_key(r)
        work_keys=dict.fromkeys(source["work_key"] for source in source_cases.get(key,()) if source["status"]=="matched")
        rows.append(record_summary(r,search=True,related=shared.get((r["id"],r["version"]),()),
                                   taxonomy=assignments.get(key,{}),works=(works[slug] for slug in work_keys)))
    controls=(f'<div id="record-filters" class="record-filters" data-topic-terms="{esc(json.dumps(facets.get("topic",[])))}" hidden>'
              '<label class="search-label">Search records <input id="record-search" type="search" autocomplete="off" placeholder="Title, DOI, work or finding"></label>'
              '<label class="outcome-label">Outcome <select id="record-outcome"><option value="">All outcomes</option>'+
              ''.join(f'<option value="{esc(k)}">{esc(v)}</option>' for k,v in OUTCOMES.items() if any(r["outcome"]==k for r in latest))+
              '</select></label><button id="clear-filters" type="button">Clear</button>'+causal_filter+browse.facet_controls(facets)+'</div>'
              f'<p id="filter-status" role="status" aria-live="polite">{count} of {count} records shown</p><p id="no-results" hidden>No records match the selected filters.</p>') if latest else ""
    discovery_links=[]
    if facets:
        discovery_links.append('<a href="discovery/index.html">Browse classifications</a>')
    if works:
        discovery_links.append('<a href="works/index.html">Source identities</a>')
    if show_updates:
        discovery_links.append('<a href="updates/index.html">Updates</a>')
    finder_links=('<p class="quiet-link">'+" · ".join(discovery_links)+'</p>') if discovery_links else ""
    write("records.html","Verification records",'<h1>Verification records</h1><p class="lead">Each finding is limited to its stated source version and checked claim.</p>'
          '<p class="small muted">Records are selected for targeted investigation, not sampled at random.</p>'+finder_links+controls+"".join(rows)+
          ('<script src="static/filter.js" defer></script>' if latest else '<p>No released records yet.</p>'),
          active="records",canonical_path="records.html",page_class="index-page")
    if facets:
        write("discovery/index.html","Browse record classifications",browse.catalogue(facets,assignments,latest),"../",
              active="records",canonical_path="discovery/",page_class="prose")
    if works:
        write("works/index.html","Audited and supporting sources",browse.work_index(works,memberships,checked_works,work_pages,versions_by_key),"../",
              active="records",canonical_path="works/",page_class="index-page")
        for slug in sorted(work_pages):
            work=works[slug]
            write(f"works/{slug}/index.html",work["title"],browse.work_page(work,checked_works[slug],versions_by_key),"../../",
                  active="records",canonical_path=f"works/{slug}/",page_class="prose")
    if show_updates:
        base=config["base_url"].rstrip("/")+"/"
        write("updates/index.html","Updates",browse.updates_page(timeline),"../",active="updates",canonical_path="updates/",page_class="prose")
        browse.write_feed(out/"updates/feed.xml",base,timeline)
        downloads=out/"data"
        downloads.mkdir(exist_ok=True)
        browse.write_data(downloads,base,data,versions_by_key,timeline)
        shutil.copy2(ROOT/"discovery.schema.json",downloads/"discovery.schema.json")
    note_rows=[]
    for r in notes:
        cid=esc(r["id"])
        report=reports[r["id"]]["current"]
        path="../"+report["path"]
        note_rows.append(f'<article class="note-entry" data-report-family="{cid}"><div class="eyebrow">{cid} · Report v{esc(report["printed_version"])} · {esc(report["publication_date"])}</div>'
                         f'<h2><a href="{esc(path)}index.html">{esc(report["title"])}</a></h2><p class="work">{esc(report["author"])}</p>'
                         f'<p><a href="{esc(path+report["pdf_name"])}">Full-text PDF</a> <span class="file-name">· <a href="../records/{cid}/index.html">Current verification record</a></span></p></article>')
    catalogue=('<h1>Technical reports</h1><p class="lead">Citable research reports and reproducible economic checks.</p>'
               f'<p class="small muted">{len(notes)} current report families. Each report has its own landing page, complete abstract, bibliographic metadata, references and full-text PDF. Open the verification record for the latest scientific status.</p>'
               +(''.join(note_rows) or '<p>No technical notes have been released.</p>'))
    write("technical-reports/index.html","Technical reports",catalogue,"../",
          active="notes",canonical_path="technical-reports/",page_class="index-page")
    # Preserve the old public URL as a navigable compatibility catalogue.
    write("technical-notes.html","Technical reports",catalogue.replace('href="../','href="'),
          active="notes",canonical_path="technical-reports/",historical=True,page_class="index-page")
    write("methodology.html","Methodology",'<h1>Methodology</h1><p class="lead">Independent, scoped verification of economic evaluations.</p>'
          '<h2>Scope and selection</h2><p>We examine specific claims in cost-benefit, cost-effectiveness, cost-utility, budget impact and related published economic evaluations. Targeted discovery prioritises consequential and checkable claims. It is not a representative sampling programme; the public record cannot establish an error rate.</p>'
          '<h2 id="search-scale">Discovery coverage</h2>'
          '<p>Across the sealed discovery batches of 23–24 December 2026 (UTC), we screened 444 evaluation families and checked claims in depth in 246 of them. In the 26 December 2026 campaign (UTC), we screened 1,067 families and checked claims in depth in 581 of them.</p>'
          '<p>A screening count requires an identified evaluation source and a located economic claim. A family groups related reports or editions of the same evaluation or model where we can identify the link. We count a family once within the reported campaign and count it as checked in depth when we substantively examine at least one of its claims. Deep checks include calculations that reproduce and comparisons that reconcile.</p>'
          '<p>These figures cover the dated batches above. Historical logs capture a mixture of search returns, repeat appearances and targeted lookups, so we report no all-time bibliographic total. The homepage publication total counts the latest public record for each released case across the site. The discovery campaigns were purposive and cannot estimate how often evaluations contain errors.</p>'
          '<h2>Independent reconstruction</h2><p>Identify the exact evaluation, published claim, inputs, units and conventions. Reconstruct the specified calculation and test alternative explanations, rounding, version differences and corrections. Distinguish incremental costs and effects, uncertainty, assumptions, and relevant decision criteria.</p>'
          '<h2>Causal attribution</h2><p>When a claim attributes costs or outcomes to an intervention, we ask what would have happened under a feasible alternative. We check whether the evidence compares the same populations, services and time periods as the economic claim, which resources would change, and which adjustments the evaluation has already made.</p>'
          '<p>Where the evidence and decision rule allow, we calculate the benefit or cost needed to reach break-even or change the preferred option. The requirement is separate from the effect supported by the evidence. The depth of the check depends on the evaluation and the claim. We publish a causal finding in the record and technical note only when it is clear, material and independently verified. We leave unresolved causal questions out unless a qualification is essential to interpreting another finding. The absence of a causal section does not establish that the evaluation identified a causal effect.</p>'
          '<h2>Interpretation</h2><p>Separate numerical and accounting discrepancies, evidence mismatches, conditional results, sensitivity, incomplete information and reproduced claims. A reproduced calculation can still answer a different question from the one claimed. AI can overstate the consequences of a discrepancy. We check whether the revised estimate changes the decision under the stated assumptions and threshold. If the available evidence cannot answer that question, we say so. Cost-benefit, cost-effectiveness and cost-utility analyses are not interchangeable.</p>'
          '<h2>Scientific and formal checking</h2><p>AI-assisted investigation and independent scientific review help test source fidelity, calculations and objections. Human confirmation is distinct from AI-supported checking. A machine-checked proof can establish a precisely specified implication, but not the accuracy of upstream empirical inputs or the fidelity of a translation by itself.</p>'
          '<h2 id="release">Publication and corrections</h2><p>Publish scoped conclusions with their evidence, limitations and reviewed supporting materials. Preserve immutable prior releases and publish explicit revisions where warranted. Our approach is constructive and non-confrontational. We raise findings directly with authors and leave any decision to pursue a formal correction to them. We never contact journals or editors about our findings or ask them to take action. For institutional reports, we may contact the responsible project team. We assess replies on their merits. A record may briefly state whether an author agrees with a specific finding. One reply speaks only for its respondent unless explicitly made on behalf of others. Silence does not imply agreement. We respect confidentiality requests and keep correspondence and attachments private unless their release is authorised.</p>'
          +replies.policy+
          '<p><a href="about.html#contact">Contact us about a verification or correction.</a></p>',
          active="methodology",canonical_path="methodology.html",page_class="prose")
    write("about.html","About",'<h1>About At Face Value</h1><p class="lead">Independent verification of economic evaluations.</p>'
          '<p>At Face Value covers cost-benefit, cost-effectiveness, cost-utility, cost-consequence and budget impact analyses, returns on investment, and related economic claims. It is a sister project to <a href="https://as-stated.github.io/">As Stated</a>, with a separate scope, audience and record collection. We approach authors in good faith and never contact journals or editors about our findings.</p>'
          '<h2>Scientific independence</h2><p>Our checks are not government advice, institutional endorsements or certifications of entire studies. We use reproducible calculations and independent scientific review; the scope and available evidence determine each conclusion.</p>'
          '<h2 id="contact">Contact, verification requests and corrections</h2><p>For author access and institutional replies, <a href="https://afv-author-replies.sergei-v-alexeev.workers.dev/verify.html">request verification</a>.</p><p>For other questions, corrections, verification of a published claim or collaboration, contact the project founder via <a href="https://www.alexeev.pw/">alexeev.pw</a>. Provide the source or DOI and the precise claim, where possible. Do not send confidential or unpublished material through public channels.</p>'
          '<p><a href="methodology.html">Read our methodology.</a> · <a href="methodology.html#right-of-reply">Submit an author reply</a></p>',
          active="about",canonical_path="about.html",page_class="prose")
    if config.get("base_url"):
        base_url=config["base_url"].rstrip("/")+"/"
        urls="".join(f"  <url><loc>{esc(base_url+path)}</loc></url>\n" for path in sorted(set(index_paths)))
        (out/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+'</urlset>\n',encoding="utf-8")
        (out/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+base_url+"sitemap.xml\n",encoding="utf-8")



def check_history(base, root=ROOT):
    base = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", base + "^{commit}"],
        cwd=root, text=True,
    ).strip()
    if subprocess.run(["git", "merge-base", "--is-ancestor", base, "HEAD"], cwd=root).returncode:
        raise ValueError("Published history baseline is not an ancestor of HEAD")
    old_paths = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "-z", base, "--", "content/published/"], cwd=root,
    ).split(b"\0")
    old_directories = {path.rpartition(b"/")[0] for path in old_paths if path}
    changes = subprocess.check_output(
        ["git", "diff", "--name-status", "--no-renames", "-z", base, "HEAD", "--", "content/published/"],
        cwd=root,
    ).split(b"\0")[:-1]
    violations = [
        path.decode("utf-8", errors="replace")
        for status, path in zip(changes[::2], changes[1::2])
        if path != b"content/published/.gitkeep"
        and (status != b"A" or path.rpartition(b"/")[0] in old_directories)
    ]
    if violations:
        raise ValueError("Published history changed: " + ", ".join(violations))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("command",choices=["check","build","check-history"])
    parser.add_argument("--base")
    parser.add_argument("--out",default="dist")
    a=parser.parse_args()
    if a.command=="check-history":
        if not a.base:parser.error("--base required")
        try:
            check_history(a.base)
        except (ValueError, subprocess.CalledProcessError) as e:
            raise SystemExit(str(e)) from e
        print("Published history unchanged");return
    c=read_json(ROOT/"site.json")
    if c["channel"]!="published":raise ValueError("Only the published channel may be built")
    records=read_releases(ROOT/"content"/"published")
    source_groups=read_json(ROOT/"related_sources.json")
    catalogue=discovery.load(ROOT/"content"/"discovery",records,validate_text,validate_links)
    replies.validate(read_json(ROOT/"content"/"replies.json"),records)
    if a.command=="check":
        _,report_versions=scholarly.collect_reports(records)
        discovery.events(records,report_versions,catalogue["updates"])
        related_cases(records,source_groups)
    if a.command=="build":
        out=(ROOT/a.out).resolve()
        if out not in {(ROOT/"dist").resolve(),(ROOT/"_site").resolve()}:raise ValueError("Use dedicated dist or _site output")
        build(out,c,records,ROOT/"static"/"style.css",source_groups,catalogue)
    print(f"{a.command}: {len(records)} released case families, {sum(map(len,records.values()))} versions")
if __name__=="__main__":main()

