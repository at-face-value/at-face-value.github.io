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
        if tag=="link" and a.get("rel")=="icon":
            self.icons.append(a.get("href"))
        if tag=="link" and a.get("rel")=="canonical":
            self.canonicals.append(a.get("href"))
        if tag=="h1": self.h1+=1
        if tag=="main" and a.get("id")=="main": self.main+=1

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
    print(f"Site audit: {len(pages)} HTML pages, {count} internal links/assets/anchors; all passed")
    return len(pages),count

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("directory",nargs="?",default="_site",type=Path)
    audit(ap.parse_args().directory)
