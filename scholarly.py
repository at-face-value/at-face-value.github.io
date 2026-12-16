"""Generate citable reports from existing, immutable AFV technical-note releases."""
from datetime import date, datetime
import hashlib
import re
import subprocess
import unicodedata


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def group(s,start):
    if start>=len(s) or s[start]!="{":
        raise ValueError("Expected braced TeX argument")
    depth=1
    i=start+1
    while i<len(s):
        if s[i]=="\\" and i+1<len(s) and s[i+1] in "{}%":
            i+=2
            continue
        if s[i]=="{":depth+=1
        elif s[i]=="}":
            depth-=1
            if not depth:return s[start+1:i],i+1
        i+=1
    raise ValueError("Unclosed TeX argument")


def macro(s,name,count=1):
    matches=list(re.finditer(r"\\"+re.escape(name)+r"\s*(?=\{)",s))
    if len(matches)!=1:raise ValueError("Expected one "+name)
    i=matches[0].end()
    values=[]
    for _ in range(count):
        while i<len(s) and s[i].isspace():i+=1
        arg,i=group(s,i)
        values.append(arg)
    return values


SUP=str.maketrans("0123456789+-t","⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ᵗ")
SUB=str.maketrans("0123456789+-","₀₁₂₃₄₅₆₇₈₉₊₋")
ACCENTS={"'":"\u0301","=":"\u0304",'"':"\u0308",chr(96):"\u0300","^":"\u0302","~":"\u0303","c":"\u0327","v":"\u030c"}


def tex_text(s,bibkeys=None):
    """Render the existing template's small metadata subset; unknown syntax fails."""
    bibkeys=bibkeys or {}
    out=[]
    i=0
    math=False
    while i<len(s):
        c=s[i]
        if c=="\\":
            m=re.match(r"\\([A-Za-z]+|.)",s[i:],re.S)
            if not m:raise ValueError("Incomplete TeX command")
            name=m[1];i+=m.end()
            if name in ("(","[",")","]"):
                math=name in ("(","[")
                continue
            if name in ("$","%","&","#","_","{","}"," "):
                out.append(name);continue
            if name in (",",";",":","newline","\\"):
                out.append(" ");continue
            if name in ("pounds","euro","texteuro","S"):
                out.append({"pounds":"£","euro":"€","texteuro":"€","S":"§"}[name])
                if s[i:i+2]=="{}":i+=2
                continue
            if name in ACCENTS:
                if s[i:i+1]=="{":v,i=group(s,i)
                else:v,i=s[i:i+1],i+1
                out.append(unicodedata.normalize("NFC",v+ACCENTS[name]))
                continue
            if name in ("emph","textit","textbf","texttt","text","mathrm","textsubscript","textsuperscript","doi","url","href","cite"):
                while i<len(s) and s[i].isspace():i+=1
                arg,i=group(s,i)
                if name in ("href","url"):
                    value=arg.replace(r"\#","#").replace(r"\%","%").replace(r"\&","&").replace(r"\_","_")
                    if name=="href":
                        label,i=group(s,i)
                        label=tex_text(label,bibkeys)
                        value=label if value in label else label+" ("+value+")"
                else:
                    value=tex_text(arg,bibkeys)
                    if name=="doi":value="https://doi.org/"+value
                    elif name=="cite":value="["+", ".join(str(bibkeys[k.strip()]) for k in value.split(","))+"]"
                    elif name=="textsubscript":value=value.translate(SUB)
                    elif name=="textsuperscript":value=value.translate(SUP)
                out.append(value);continue
            raise ValueError("Unsupported report metadata command: "+name)
        elif c=="$":
            math=not math
        elif c in "{}":
            pass
        elif c=="~":
            out.append(" ")
        elif c in "^_" and math:
            if s[i+1:i+2]=="{":v,end=group(s,i+1)
            else:v,end=s[i+1:i+2],i+2
            translated=v.translate(SUP if c=="^" else SUB)
            out.append(translated if translated!=v else c+"("+v+")")
            i=end;continue
        elif s[i:i+3]=="---":
            out.append("—");i+=3;continue
        elif s[i:i+2]=="--":
            out.append("–");i+=2;continue
        elif s[i:i+2]==chr(96)*2:
            out.append("“");i+=2;continue
        elif s[i:i+2]=="''":
            out.append("”");i+=2;continue
        else:out.append(c)
        i+=1
    if math:raise ValueError("Unbalanced math delimiter in report text")
    return re.sub(r"\s+"," ","".join(out)).strip()


def normalized(s):
    # Tolerate line breaks, discretionary hyphenation, ligatures and typography.
    s=unicodedata.normalize("NFKC",s).casefold()
    return "".join(c for c in s if c.isalnum() or c in "£€$%")


def bibliography(source):
    bib=re.search(r"\\begin\{thebibliography\}\{[^{}]+\}(.*?)\\end\{thebibliography\}",source,re.S)
    if bib:
        items=re.split(r"\\bibitem\{([^{}]+)\}",bib[1])
        if items[0].strip() or len(items)<3 or len(items)%2!=1:
            raise ValueError("Unsupported bibliography layout")
        keys={items[i]:(i+1)//2 for i in range(1,len(items),2)}
        return [tex_text(items[i],keys) for i in range(2,len(items),2)]
    tail=re.search(r"\\AFVSection\{References?\}(.*?)\\end\{document\}",source,re.S)
    if not tail:raise ValueError("No conventional bibliography section")
    raw=tail[1]
    enum=re.search(r"\\begin\{enumerate\}(.*?)\\end\{enumerate\}",raw,re.S)
    if enum:
        clean=re.sub(r"\\setlength\{\\(?:itemsep|parsep)\}\{[^{}]+\}","",enum[1])
        items=re.split(r"\\item\b",clean)
        if items[0].strip():raise ValueError("Unsupported reference-list prefix")
        return [tex_text(x) for x in items[1:]]
    return [tex_text(raw)]


def metadata(record,pdf):
    source_path=next((p for p in record["_artifact_paths"] if p.name=="technical_note.tex"),None)
    if source_path is None:raise ValueError("Technical note source missing")
    source=source_path.read_text(encoding="utf-8-sig")
    cid,printed_version,printed_date,_=macro(source,"AFVMeta",4)
    if cid!=record["id"] or not re.fullmatch(r"[1-9]\d*(?:\.\d+)?",printed_version):
        raise ValueError("Technical note identity mismatch")
    issued=datetime.strptime(printed_date,"%d %B %Y").date().isoformat()
    publication=date.fromisoformat(record["release_date"]).isoformat()
    if issued>publication:raise ValueError("Printed date later than publication date")
    title=tex_text(macro(source,"AFVTitle")[0])
    abstract=tex_text(macro(source,"AFVAbstract")[0])
    refs=bibliography(source)
    if not title or not abstract or not refs or any(not x.strip() for x in refs):
        raise ValueError("Title, complete abstract and references required")
    info=subprocess.check_output(["pdfinfo",str(pdf)],encoding="utf-8",errors="strict")
    fields=dict((a.strip(),b.strip()) for line in info.splitlines() if ":" in line for a,b in [line.split(":",1)])
    if normalized(title)!=normalized(fields.get("Title","")):
        raise ValueError("PDF/source title mismatch: "+title)
    if fields.get("Author")!="At Face Value":
        raise ValueError("PDF attribution requires review: "+fields.get("Author",""))
    if pdf.stat().st_size>5_000_000 or fields.get("Encrypted","no").lower().startswith("yes"):
        raise ValueError("Technical report must be a small, unencrypted PDF")
    first=subprocess.check_output(["pdftotext","-f","1","-l","1","-layout",str(pdf),"-"],encoding="utf-8",errors="strict")
    m=re.search(r"\bAbstract\.\s*(.*?)(?:\r?\n\s*\r?\n|\f)",first,re.S)
    if not m or normalized(m[1])!=normalized(abstract):
        raise ValueError("PDF/source abstract mismatch: "+str(m[1] if m else "not found")+" | "+abstract)
    if "At Face Value" not in first or cid not in first:
        raise ValueError("Missing first-page collective byline/report identity")
    full=subprocess.check_output(["pdftotext","-layout",str(pdf),"-"],encoding="utf-8",errors="strict")
    if not re.search(r"(?m)^\s*References?\s*$",full):
        raise ValueError("Searchable PDF bibliography heading missing")
    return {"id":cid,"title":fields["Title"],"author":fields["Author"],"abstract":abstract,"references":refs,
            "printed_version":printed_version,"printed_date":issued,"publication_date":publication,
            "case_version":record["version"],"sha256":digest(pdf),"source_sha256":digest(source_path),
            "pages":int(fields["Pages"]),"path":f'records/{cid}/v{record["version"]}/',"pdf_name":pdf.name}


def collect_reports(records):
    reports={};by_version={}
    for cid,versions in records.items():
        seen={};editions=[]
        for r in versions:
            pdf=next((p for p in r.get("_artifact_paths",[]) if p.name=="technical_note.pdf"),None)
            if pdf is None:continue
            key=digest(pdf)
            if key in seen:
                item=seen[key]
                source=next((p for p in r["_artifact_paths"] if p.name=="technical_note.tex"),None)
                if source is None or digest(source)!=item["source_sha256"]:
                    raise ValueError(cid+": identical PDF with changed/missing source")
            else:
                try:item=metadata(r,pdf)
                except Exception as e:raise ValueError(f"{cid} v{r['version']}: {e}") from e
                if editions:
                    # Different PDF bytes are a new note edition, not a new
                    # publication of the same printed version.
                    order=lambda v: tuple(map(int,v.split(".")))
                    if order(item["printed_version"])<=order(editions[-1]["printed_version"]):
                        raise ValueError(cid+": changed report PDF needs a higher printed edition")
                seen[key]=item;editions.append(item)
            by_version[(cid,r["version"])]=item
        if editions:
            reports[cid]={"editions":editions,"current":item}
    return reports,by_version


def bibtex(report, config):
    """Export the identified report edition using its canonical landing URL."""
    edition = report["printed_version"]
    key = f'{report["id"]}-v{edition}'
    url = config["base_url"].rstrip("/") + "/" + report["path"]
    tex_special = {
        **{char: "\\" + char for char in "&%$#_{}"},
        "\\": r"\textbackslash{}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
    }
    def literal(value):
        return "{" + "".join(tex_special.get(char, char) for char in value) + "}"

    fields = {
        "author": "{" + literal(report["author"]) + "}",
        "title": "{" + literal(report["title"]) + "}",
        "institution": literal(config["name"]),
        "year": literal(report["publication_date"][:4]),
        "date": literal(report["publication_date"]),
        "number": literal(report["id"]),
        "type": literal(f"Technical report, edition {edition}"),
        "edition": literal(edition),
        "url": "{" + url + "}",
    }
    return f"@techreport{{{key},\n" + ",\n".join(f"  {name} = {value}" for name, value in fields.items()) + "\n}"


def citation_tags(report,config):
    base=config["base_url"].rstrip("/")+"/"
    return {
        "citation_title":report["title"],
        "citation_author":report["author"],
        "citation_publication_date":report["publication_date"].replace("-","/"),
        "citation_technical_report_institution":config["name"],
        "citation_technical_report_number":report["id"],
        "citation_pdf_url":base+report["path"]+report["pdf_name"],
    }

