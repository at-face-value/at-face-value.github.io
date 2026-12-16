"""Audit the generated site's local navigation, assets, metadata and anchors."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse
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
        self.h1=0
        self.main=0
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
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
                assert "../"+report["path"]+"index.html" in catalogue.links,(p,"superseded edition discoverability")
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
