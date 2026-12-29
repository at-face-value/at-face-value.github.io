"""Audit the generated site's local navigation, assets, metadata and anchors."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse
import json
import xml.etree.ElementTree as ET

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids=Counter()
        self.links=[]
        self.meta={}
        self.meta_counts=Counter()
        self.text_by_id={}
        self.capture=None
        self.icons=[]
        self.canonicals=[]
        self.cards={}
        self.report_families=Counter()
        self.h1=0
        self.main=0
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="article" and "data-report-family" in a:
            self.report_families[a["data-report-family"]]+=1
        if tag=="article" and "data-case-version" in a:
            key=a["data-case-version"]
            assert key not in self.cards,(key,"duplicate catalogue card")
            self.cards[key]=a
        if a.get("id"):
            self.ids[a["id"]]+=1
        if tag in {"a","link","script","img"}:
            for attr in ("href","src"):
                if a.get(attr):
                    self.links.append(a[attr])
        if tag=="meta" and a.get("name"):
            self.meta[a["name"]]=a.get("content","")
            self.meta_counts[a["name"]]+=1
        if a.get("id") in {"report-title","report-author","report-abstract","report-citation","report-bibtex","report-references"}:
            assert "hidden" not in a, a["id"]
            self.capture=(tag,a["id"])
            self.text_by_id[a["id"]]=""
        if tag=="link" and a.get("rel")=="icon":
            self.icons.append(a.get("href"))
        if tag=="link" and a.get("rel")=="canonical":
            self.canonicals.append(a.get("href"))
        if tag=="h1": self.h1+=1
        if tag=="main" and a.get("id")=="main": self.main+=1

    def handle_data(self, data):
        if self.capture:
            self.text_by_id[self.capture[1]]+=data

    def handle_endtag(self, tag):
        if self.capture and self.capture[0]==tag:
            self.capture=None


def audit_reports(root,pages):
    """Check actual generated report pages against the immutable public notes."""
    import build
    import scholarly
    config=build.read_json(build.ROOT/"site.json")
    records=build.read_releases(build.ROOT/"content"/"published")
    reports,by_version=scholarly.collect_reports(records)
    expected=set()
    catalogue=pages[root/"technical-reports/index.html"]
    assert catalogue.report_families==Counter({cid:1 for cid in reports}), "Expected one card per report family"
    assert not catalogue.ids["superseded-editions"]
    for cid,family in reports.items():
        current=family["current"]
        assert "../"+current["path"]+"index.html" in catalogue.links, (cid,"not discoverable from catalogue")
        for report in family["editions"]:
            p=root/report["path"]/"index.html"
            expected.add(p)
            page=pages[p]
            tags=scholarly.citation_tags(report,config)
            assert {k:v for k,v in page.meta.items() if k.startswith("citation_")}==tags,(p,"citation tags")
            assert all(page.meta_counts[k]==1 for k in tags),(p,"duplicate citation tags")
            assert page.canonicals==[config["base_url"].rstrip("/")+"/"+report["path"]],(p,"report canonical")
            assert page.text_by_id["report-title"]==report["title"],(p,"visible report title")
            assert page.text_by_id["report-author"]==report["author"],(p,"visible report author")
            assert page.text_by_id["report-abstract"]==report["abstract"],(p,"complete abstract")
            assert all(ref in page.text_by_id["report-references"] for ref in report["references"]),(p,"references")
            assert report["id"] in page.text_by_id["report-citation"],(p,"suggested citation")
            assert page.canonicals[0] in page.text_by_id["report-citation"],(p,"citation edition URL")
            assert page.text_by_id["report-bibtex"]==scholarly.bibtex(report,config),(p,"BibTeX")
            if report != current:
                assert "../"+report["path"]+"index.html" not in catalogue.links,(p,"historical edition in catalogue")
                current_page=pages[root/current["path"]/"index.html"]
                assert f'../v{report["case_version"]}/index.html' in current_page.links,(p,"superseded edition discoverability")
                assert current_page.ids["report-editions"]==1,(p,"edition disclosure")
                assert f'../v{current["case_version"]}/index.html' in page.links,(p,"current edition link")
            assert report["pdf_name"] in page.links and "../index.html" in page.links,(p,"report access")
            assert scholarly.digest(p.parent/report["pdf_name"])==report["sha256"],(p,"released PDF bytes")
            assert ("noindex" in page.meta.get("robots",""))==(report!=current),(p,"report indexability")
        for version in records[cid]:
            # Check both the immutable-version view and the current case view.
            case_pages=[pages[root/"records"/cid/f'v{version["version"]}.html']]
            if version is records[cid][-1]:
                case_pages.append(pages[root/"records"/cid/"index.html"])
            for case_page in case_pages:
                for artifact in version.get("_artifact_paths",[]):
                    href=f'v{version["version"]}/{artifact.name}'
                    if artifact.suffix.lower() in {".tex",".sty",".cls",".bib"}:
                        assert href not in case_page.links,(cid,"typesetting file exposed")
                    else:
                        assert href in case_page.links,(cid,"verification artifact missing")
            report=by_version.get((cid,version["version"]))
            if report:
                case_page=pages[root/"records"/cid/f'v{version["version"]}.html']
                assert f'v{report["case_version"]}/index.html' in case_page.links,(cid,"case-to-report link")
    actual={p for p,page in pages.items() if any(k.startswith("citation_") for k in page.meta)}
    assert actual==expected,"Missing or duplicate scholarly report landing pages"
    print(f"Scholarly audit: {len(reports)} report families, {len(expected)} distinct report editions; metadata, full abstracts, references, PDF hashes and discoverability passed")
    audit_discovery(root,pages,records,by_version,config)


def audit_discovery(root,pages,records,report_versions,config):
    import build
    import browse
    import discovery

    data=discovery.load(build.ROOT/"content/discovery",records,build.validate_text,build.validate_links)
    released={discovery.case_key(record):record for family in records.values() for record in family}
    current={discovery.case_key(family[-1]) for family in records.values()}
    assignments=data["assignments"]
    sources=data["work_data"] or {"cases": {}, "works": {}}
    base=config["base_url"].rstrip("/")+"/"
    export=json.loads((root/"data/discovery.json").read_text(encoding="utf-8"))
    schema=json.loads((root/"data/discovery.schema.json").read_text(encoding="utf-8"))
    assert schema["$id"]==base+"data/discovery.schema.json"
    assert export["schema_version"]==1 and export["base_url"]==base and export["description"]==browse.DESCRIPTION
    assert set(export["case_versions"])==released.keys()
    assert export.get("taxonomy")==data["taxonomy"] and export.get("sources")==data["work_data"]
    assert export["events"]==discovery.events(records,report_versions,data["updates"])
    cards=pages[root/"records.html"].cards
    assert set(cards)==current,"Catalogue must contain exactly current case versions"
    causal={key for key in current if "causal_attribution" in released[key]}
    assert {key for key,card in cards.items() if card.get("data-causal")=="1"}==causal
    assert bool(pages[root/"records.html"].ids["record-causal"])==bool(causal)
    assert ("records.html?causal=1" in pages[root/"index.html"].links)==bool(causal)
    if causal:
        assert f"Explore {len(causal)} record" in (root/"index.html").read_text(encoding="utf-8")
    for key,record in released.items():
        projected=export["case_versions"][key]
        exact=discovery.case_path(record)
        current_path=f'records/{record["id"]}/'
        assert (projected["case_path"],projected["current_case_path"],projected["is_current"])==(exact,current_path,key in current)
        assert (projected["title"],projected["outcome"],projected["release_date"])==(record["title"],record["outcome"],record["release_date"])
        report=report_versions.get((record["id"],record["version"]))
        if report:
            assert projected["report_path"]==report["path"] and projected["report_edition"]==report["printed_version"]
        case_pages=[pages[root/exact]]
        if key in current:
            case_pages.append(pages[root/current_path/"index.html"])
            badge=current_path+"index.html#causal-attribution"
            assert (badge in pages[root/"records.html"].links)==(key in causal),key
            for axis in discovery.FACETS:
                assert cards[key].get(f"data-{axis}","").split()==assignments.get(key,{}).get(axis,[])
        for page in case_pages:
            assert bool(page.ids["causal-attribution"])==("causal_attribution" in record),key
            assert bool(page.ids["classifications"])==any(assignments.get(key,{}).values())
            assert bool(page.ids["source-identities"])==any(source["status"]=="matched" for source in sources["cases"].get(key,()))
            for source in sources["cases"].get(key, ()):
                if "archive_url" in source:
                    assert source["url"] in page.links and source["archive_url"] in page.links, key

    groups=browse.work_groups(sources)
    checked=browse.work_groups(sources,checked_only=True)
    expected_works={slug:group for slug,group in checked.items() if len({key.split("/")[0] for key in group})>1}
    actual_works={p.parent.name for p in pages if p.parent.parent==root/"works"}
    assert set(expected_works)==actual_works,"Only shared sources have dedicated work pages"
    for slug,group in expected_works.items():
        page=pages[root/"works"/slug/"index.html"]
        assert all("../../"+discovery.case_path(released[key]) in page.links for key in group)
    feed=ET.parse(root/"updates/feed.xml")
    atom={"a":"http://www.w3.org/2005/Atom"}
    ids=[entry.findtext("a:id",namespaces=atom) for entry in feed.findall("a:entry",atom)]
    events=browse.sorted_events(export["events"])
    assert ids==[base+event["case_path"] for event in events]
    print(f"Discovery audit: {len(assignments.keys() & current)}/{len(current)} current classifications, "
          f"{len(groups)} verified works, {len(expected_works)} shared-work pages, {len(events)} release events and {len(ids)} Atom entries passed")

def audit(root):
    root=Path(root).resolve()
    pages={p:Page(p.read_text(encoding="utf-8")) for p in sorted(root.rglob("*.html"))}
    assert pages, "No generated HTML pages"
    count=0
    for p,page in pages.items():
        rel=p.relative_to(root)
        assert page.h1==1 and page.main==1, (rel,"heading/main")
        assert not [k for k,v in page.ids.items() if v>1], (rel,"duplicate IDs")
        assert page.meta.get("description") and page.meta.get("color-scheme")=="light dark", (rel,"metadata")
        assert len(page.icons)==1, (rel,"favicon")
        if len(rel.parts)==3 and rel.parts[0]=="records" and rel.parts[1].startswith("AFV-"):
            sections=("sources","materials","author-response","versions")
            assert [key for key in page.ids if key in sections]==list(sections),(rel,"record section order")
            jumps=["#"+key for key in sections[:3]]
            assert [link for link in page.links if link in jumps][:3]==jumps,(rel,"record jump link order")
            assert all(key in page.ids for key in ("signed-replies","plain-replies","direct-reply")),(rel,"register access")
            assert "../../static/register.js" in page.links and "../../static/register.css" in page.links
        if page.canonicals:
            assert len(page.canonicals)==1, (rel,"canonical")
        for link in page.links:
            url=urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target=(root/unquote(url.path.lstrip("/")) if url.path.startswith("/") else p.parent/unquote(url.path)).resolve() if url.path else p
            assert target.is_relative_to(root), (rel,link,"outside output")
            if target.is_dir():
                target=target/"index.html"
            assert target.is_file(), (rel,link,"broken link")
            if url.fragment and target in pages:
                assert unquote(url.fragment) in pages[target].ids,(rel,link,"missing anchor")
            count+=1
    icon=root/"static/favicon.svg"
    assert ET.parse(icon).getroot().tag=="{http://www.w3.org/2000/svg}svg"
    sitemap=root/"sitemap.xml"
    if sitemap.exists():
        ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls=[x.text for x in ET.parse(sitemap).findall(".//s:loc",ns)]
        canonical=[p.canonicals[0] for p in pages.values() if p.canonicals and "noindex" not in p.meta.get("robots","")]
        assert len(urls)==len(set(urls)) and set(urls)==set(canonical), "Sitemap/current page mismatch"
        assert (root/"robots.txt").is_file()
    audit_reports(root,pages)
    print(f"Site audit: {len(pages)} HTML pages, {count} internal links/assets/anchors; all passed")
    return len(pages),count

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("directory",nargs="?",default="_site",type=Path)
    audit(ap.parse_args().directory)
