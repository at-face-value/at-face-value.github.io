"""Static, dependency-free website for scoped economic-evaluation checks."""
from pathlib import Path
from datetime import date
import argparse, hashlib, html, json, re, shutil, subprocess
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parent
REQUIRED={"id","version","title","work","release_date","outcome","claim","reported_result","reconstruction","scope","implications","limitations","sources"}
OPTIONAL={"evidence","author_response","formal_check"}
OUTCOMES={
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
def page(config,title,body,base=""):
    name=esc(config["name"]); nav="".join(f'<a href="{base}{url}">{label}</a>' for url,label in [("index.html","Home"),("records.html","Records"),("methodology.html","Methodology"),("about.html","About")])
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)} | {name}</title><link rel="stylesheet" href="{base}static/style.css"></head>
<body><header><div class="wrap"><a class="wordmark" href="{base}index.html">{name}</a><nav aria-label="Main navigation">{nav}</nav></div></header><main class="wrap">{body}</main><footer class="wrap"><p>{name} · Independent research initiative · Scope-specific checks, not blanket certification.</p></footer></body></html>"""
def record_body(r,versions):
    parts=[f'<div class="eyebrow">{esc(r["id"])} · Version {r["version"]} · {esc(r["release_date"])}</div>',f'<h1>{esc(r["title"])}</h1>',paragraph(r["work"]),f'<p class="outcome">{esc(OUTCOMES[r["outcome"]])}</p>']
    for k,label in [("claim","Claim under review"),("reported_result","Reported result"),("reconstruction","Independent reconstruction"),("scope","What was checked"),("implications","Economic implications"),("limitations","What remains unresolved")]:
        parts.extend([f"<h2>{label}</h2>",paragraph(r[k])])
    for key,label in [("formal_check","Formal verification"),("author_response","Author response")]:
        if key in r:parts.extend([f"<h2>{label}</h2>",paragraph(r[key])])
    parts.extend(["<h2>Sources</h2>",links(r["sources"])])
    if r.get("evidence"):parts.extend(["<h2>Supporting evidence</h2>",links(r["evidence"])])
    if r.get("_artifact_paths"):
        parts.append("<h2>Download verification materials</h2><ul>"+"".join(f'<li><a href="v{r["version"]}/{esc(f.name)}">{esc(f.name)}</a></li>' for f in r["_artifact_paths"])+"</ul>")
    parts.append("<h2>Version history</h2><ul>"+"".join(f'<li><a href="v{x["version"]}.html">v{x["version"]}</a> · {esc(x["release_date"])}</li>' for x in versions)+"</ul>")
    return "".join(parts)
def build(out,config,records,css):
    # Never overwrite an arbitrary directory; builds are generated in a dedicated output tree.
    if out.exists():
        if not ((out/".generated-afv").is_file() or (out/".generated-bcr").is_file()):raise ValueError("Refusing to replace non-generated output")
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out/".generated-afv").write_text("generated output\n",encoding="utf-8")
    (out/"static").mkdir()
    shutil.copy2(css,out/"static"/"style.css")
    shutil.copy2(ROOT/"static"/"filter.js",out/"static"/"filter.js")
    def write(path,title,body,base=""):
        p=out/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(page(config,title,body,base),encoding="utf-8")
    home=f'<div class="eyebrow">Independent research initiative</div><h1>{esc(config["descriptor"])}</h1><p class="lead">{esc(config["tagline"])}</p><p>Economic evaluations inform public spending, healthcare, infrastructure and social programmes. We independently check precisely identified calculations, model assumptions and source inputs, and document both successful reproductions and discrepancies.</p><p><a class="action" href="records.html">Explore verification records</a></p><h2>Our approach</h2><p>Each record states the original claim, the evidence, the result of an independent check and its limits. A reproduced number does not establish causal validity or certify an entire evaluation.</p>'
    if not records:home+="<h2>Project in development</h2><p>No public verification records have been released.</p>"
    write("index.html","Home",home)
    rows=[]
    for cid,versions in records.items():
        r=versions[-1]
        rows.append(f'<article class="record" data-outcome="{esc(r["outcome"])}"><div class="eyebrow">{esc(cid)} · v{r["version"]}</div><h2><a href="records/{esc(cid)}/index.html">{esc(r["title"])}</a></h2>{paragraph(r["work"])}<p class="outcome">{esc(OUTCOMES[r["outcome"]])}</p>{paragraph(r["scope"])}</article>')
        for v in versions:
            write(f'records/{cid}/v{v["version"]}.html',v["title"],record_body(v,versions),"../../")
            if v.get("_artifact_paths"):
                artifact_dir=out/"records"/cid/f'v{v["version"]}'
                artifact_dir.mkdir(parents=True,exist_ok=True)
                for f in v["_artifact_paths"]:
                    shutil.copy2(f,artifact_dir/f.name)
        write(f"records/{cid}/index.html",r["title"],record_body(r,versions),"../../")
    controls=("<div class=\"record-filters\"><label>Search records <input id=\"record-search\" type=\"search\" autocomplete=\"off\" placeholder=\"Title, work or finding\"></label>"
              "<label>Outcome <select id=\"record-outcome\"><option value=\"\">All outcomes</option>"+
              "".join(f'<option value="{esc(k)}">{esc(v)}</option>' for k,v in OUTCOMES.items())+
              "</select></label></div><p id=\"filter-status\" role=\"status\" aria-live=\"polite\"></p>") if rows else ""
    write("records.html","Records","<h1>Verification records</h1><p>Each finding is limited to its stated source version and checked claim.</p>"+controls+("".join(rows) or "<p>No released records yet.</p>")+("<script src=\"static/filter.js\" defer></script>" if rows else ""))
    write("methodology.html","Methodology","<h1>Methodology</h1><h2>Independent reconstruction</h2><p>Identify the exact evaluation, published claim, inputs, units and conventions. Reconstruct the specified calculation and test alternative explanations, rounding, version differences and corrections.</p><h2>Interpretation</h2><p>Separate numerical and accounting discrepancies, evidence mismatches, conditional results, sensitivity, incomplete information and reproduced claims. Distinguish a changed estimate from a changed decision, using the appropriate economic criterion. Cost-benefit, cost-effectiveness and cost-utility analyses are not interchangeable.</p><h2>Scientific and formal checking</h2><p>Use independent scientific review for consequential claims. A machine-checked proof can establish a precisely specified implication, but not the accuracy of upstream empirical inputs or the fidelity of a translation by itself.</p><h2>Corrections</h2><p>Retain original versions and publish explicit revisions where warranted. Author replies are evaluated on their merits; silence does not imply agreement. Targeted discovery cannot estimate error prevalence.</p>")
    write("about.html","About","<h1>About</h1><p>An independent research initiative covering cost-benefit, cost-effectiveness, cost-utility, cost-consequence and budget impact analyses, returns on investment, and related economic claims. It is a sister project to <a href=\"https://as-stated.github.io/\">As Stated</a>, with a separate scope, audience and record collection.</p><p>Our checks are not government advice, institutional endorsements or certifications of entire studies. For questions, corrections or collaboration, contact the project founder via <a href=\"https://www.alexeev.pw/\">alexeev.pw</a>.</p>")
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("command",choices=["check","build","check-history"])
    parser.add_argument("--base")
    parser.add_argument("--out",default="dist")
    a=parser.parse_args()
    if a.command=="check-history":
        if not a.base:parser.error("--base required")
        changed=subprocess.check_output(["git","diff","--name-status","--no-renames","--diff-filter=MDTR",a.base,"HEAD","--","content/published/"],cwd=ROOT,text=True)
        if any(line.split("\t")[-1]!="content/published/.gitkeep" for line in changed.splitlines()):raise SystemExit("Published history changed: "+changed)
        print("Published history unchanged");return
    c=read_json(ROOT/"site.json")
    if c["channel"]!="published":raise ValueError("Only the published channel may be built")
    records=read_releases(ROOT/"content"/"published")
    if a.command=="build":
        out=(ROOT/a.out).resolve()
        if out not in {(ROOT/"dist").resolve(),(ROOT/"_site").resolve()}:raise ValueError("Use dedicated dist or _site output")
        build(out,c,records,ROOT/"static"/"style.css")
    print(f"{a.command}: {len(records)} released case families, {sum(map(len,records.values()))} versions")
if __name__=="__main__":main()

