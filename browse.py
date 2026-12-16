"""Render generated discovery views using public, exact release references."""
import html
import json
from xml.etree import ElementTree as ET

import discovery


DESCRIPTION = "Classifications describe the scoped published checks. Counts describe the records selected by At Face Value."


def esc(value):
    return html.escape(str(value))


def facet_controls(facets):
    controls = []
    for axis, label in discovery.FACETS.items():
        if axis not in facets:
            continue
        choices = "".join(f'<label><input type="checkbox" name="{axis}" value="{esc(term["id"])}"> {esc(term["label"])}</label>'
                          for term in facets[axis])
        controls.append(f'<details class="facet"><summary>{label}<span class="facet-count"></span></summary>'
                        f'<fieldset data-facet="{axis}"><legend class="visually-hidden">{label}</legend>{choices}</fieldset></details>')
    return (
        '<div class="record-facets"><label class="topic-mode"><input type="checkbox" id="include-topic-matches" checked> Include topic matches</label>'
        '<p class="small">Choose any values within a facet. Results must match each selected facet.</p>'
        '<div class="facet-options">' + "".join(controls) + '</div></div>'
    ) if controls else ""


def case_facets(facets, assignments):
    items = []
    for axis, label in discovery.FACETS.items():
        if not assignments.get(axis):
            continue
        links = ", ".join(f'<a href="../../discovery/index.html#{axis}-{esc(term["id"])}">{esc(term["label"])}</a>'
                          for term in facets[axis] if term["id"] in assignments[axis])
        items.append(f'<div><dt>{label}</dt><dd>{links}</dd></div>')
    return ('<section class="record-section"><h2 id="classifications">Catalogue classifications</h2>'
            '<dl class="discovery-facts">' + "".join(items) + '</dl></section>') if items else ""


def catalogue(facets, assignments, current):
    sections = []
    for axis, label in discovery.FACETS.items():
        if axis not in facets:
            continue
        terms = []
        for term in facets[axis]:
            term_id = term["id"]
            linked = [record for record in current if term_id in assignments.get(discovery.case_key(record), {}).get(axis, ())]
            rows = "".join(f'<li><a href="../{discovery.case_path(record)}">{esc(record["title"])}</a>'
                           f' <span class="small">{esc(record["id"])}</span></li>' for record in linked)
            listing = f'<ul>{rows}</ul>' if rows else "<p>No current records with this classification.</p>"
            terms.append(f'<details id="{axis}-{term_id}"><summary>{esc(term["label"])} ({len(linked)})</summary>{listing}</details>')
        sections.append(f'<section class="record-section"><h2>{label}</h2>{"".join(terms)}</section>')
    return (f'<h1>Browse record classifications</h1><p class="lead">{DESCRIPTION}</p>'
            '<p><a href="../records.html">All verification records and filters</a> · '
            '<a href="../data/discovery.json" download>Download discovery data (JSON)</a> · '
            '<a href="../data/discovery.schema.json">JSON Schema</a></p>' + "".join(sections))


def work_label(identifier):
    names = {"doi": "DOI", "pmid": "PMID", "isbn": "ISBN", "openalex": "OpenAlex", "report-number": "Report number"}
    kind = identifier["type"]
    return f'{names.get(kind, kind.replace("-", " ").capitalize())} {identifier["value"]}'


def work_search(work):
    return " ".join([work["title"], work["url"], str(work.get("year", "")), work.get("organization", ""),
                     work.get("venue", ""), *(work_label(i) for i in work["identifiers"])])


def work_index(works, memberships, audited, work_pages, versions):
    rows = []
    for slug, work in sorted(works.items(), key=lambda item: (item[1]["title"].casefold(), item[0])):
        ids = " · ".join(esc(work_label(identifier)) for identifier in work["identifiers"])
        href = f"{slug}/index.html" if slug in work_pages else work["url"]
        cases = ""
        if slug not in work_pages:
            case_links = [f'<a href="../{discovery.case_path(versions[key])}">{esc(key)}</a>'
                          for key in sorted(memberships[slug])]
            cases = '<p class="small">Verification records · ' + " · ".join(case_links) + '</p>'
        role = "Audited source" if slug in audited else "Supporting source"
        rows.append(f'<article class="record" data-search="{esc(work_search(work))}">'
                    f'<h2><a href="{esc(href)}">{esc(work["title"])}</a></h2>'
                    f'<p class="small">{role}' + (f' · {ids}' if ids else "") + '</p>' + cases + '</article>')
    return ('<h1>Audited and supporting sources</h1><p class="lead">Find identified studies, reports and their verification records.</p>'
            '<p>Source identities are based on released links or checks against the listed metadata providers. '
            'The discovery data includes provenance for each identity.</p>'
            '<p><a href="../records.html">All verification records</a> · '
            '<a href="../data/discovery.json" download>Download discovery data (JSON)</a> · '
            '<a href="../data/discovery.schema.json">JSON Schema</a></p>'
            '<div id="record-filters" class="record-filters" data-result-noun="sources" hidden>'
            '<label class="search-label">Search sources <input id="record-search" type="search" autocomplete="off" placeholder="Title, DOI or report number"></label>'
            '<button id="clear-filters" type="button">Clear</button></div>'
            f'<p id="filter-status" role="status" aria-live="polite">{len(rows)} of {len(rows)} sources shown</p>'
            '<p id="no-results" hidden>No sources match the search.</p>'
            + "".join(rows) + '<script src="../static/filter.js" defer></script>')


def work_groups(work_data, *, checked_only=False):
    groups = {}
    for key, sources in work_data["cases"].items():
        audited = {source["work_key"] for source in sources if source["status"] == "matched" and source["role"] == "audited"}
        for source in sources:
            if source["status"] == "matched" and (not checked_only or
                    source["role"] in {"audited", "alternate"} and source["work_key"] in audited):
                groups.setdefault(source["work_key"], {}).setdefault(key, []).append(source)
    return groups


def source_link(source):
    details = [source.get(key) for key in ("role", "format", "edition", "locator")]
    links = f'<a href="{esc(source["url"])}">{esc(source["label"])}</a>'
    if "archive_url" in source:
        links += f' · <a href="{esc(source["archive_url"])}">Archived copy</a>'
    return links + ' <span class="small">' + " · ".join(esc(value) for value in details if value) + '</span>'


def case_sources(sources, works, work_pages):
    if not sources:
        return ""
    audited = {source["work_key"] for source in sources if source["status"] == "matched" and source["role"] == "audited"}
    rows = {"Audited works": [], "Supporting sources": []}
    for source in sources:
        if source["status"] == "matched":
            slug = source["work_key"]
            work = works[slug]
            identity = (f'<a href="../../works/{slug}/index.html">{esc(work["title"])}</a>'
                        if slug in work_pages else esc(work["title"]))
            heading = "Audited works" if slug in audited and source["role"] in {"audited", "alternate"} else "Supporting sources"
            rows[heading].append(f'<li>{identity}<br>{source_link(source)}</li>')
    sections = "".join(f'<h3>{heading}</h3><ul>{"".join(entries)}</ul>' for heading, entries in rows.items() if entries)
    return ('<section class="record-section"><h2 id="source-identities">Source identities</h2>'
            + sections + '</section>') if sections else ""


def work_page(work, memberships, versions):
    bibliography = [work.get("organization"), work.get("venue"), work.get("year")]
    citation = " · ".join(esc(item) for item in bibliography if item)
    ids = " · ".join(esc(work_label(identifier)) for identifier in work["identifiers"])
    checks = []
    for key in sorted(memberships):
        record = versions[key]
        sources = "".join(f'<li>{source_link(source)}</li>' for source in memberships[key])
        checks.append(f'<li><a href="../../{discovery.case_path(record)}">{esc(record["title"])}</a>'
                      f' <span class="small">{esc(key)}</span><ul>{sources}</ul></li>')
    providers = "".join(f'<li><a href="{esc(item["url"])}">{esc(item["provider"])}</a>'
                        f' <span class="small">Retrieved {esc(item["retrieved_on"])}</span>'
                        f'<p class="small">{esc(item["match"])}</p></li>'
                        for item in work["provenance"])
    return ('<p class="back-link"><a href="../index.html">All source identities</a></p>'
            f'<h1>{esc(work["title"])}</h1>'
            + (f'<p>{citation}</p>' if citation else "") + (f'<p>{ids}</p>' if ids else "")
            + f'<p><a class="action" href="{esc(work["url"])}">Open source</a></p>'
            '<section class="record-section"><h2>Verification records</h2><ul>'
            + "".join(checks) + '</ul></section><section class="record-section"><h2>Source identity and metadata</h2><ul>'
            + providers + '</ul></section>')


def update_label(kind):
    return "New verification record" if kind == "release" else discovery.UPDATE_KINDS[kind]


def sorted_events(events):
    def display_order(item):
        key, event = item
        family, version = key.split("/v")
        return event["date"], event["kind"] != "release", family, int(version)
    return [event for _, event in sorted(events.items(), key=display_order, reverse=True)]


def updates_page(events):
    sections = []
    editions = [event for event in sorted_events(events) if event["kind"] != "release"]
    releases = [event for event in sorted_events(events) if event["kind"] == "release"]
    for heading, entries in (("Revisions and responses", editions), ("New verification records", releases)):
        if not entries:
            continue
        rows = []
        for event in entries:
            report = (f'<p><a href="../{event["report_path"]}index.html">Technical report edition {esc(event["report_edition"])}</a></p>'
                      if "report_path" in event else "")
            rows.append(f'<article class="note-entry"><p class="small"><time datetime="{event["date"]}">{event["date"]}</time>'
                        f' · {update_label(event["kind"])}</p><h3><a href="../{event["case_path"]}">{esc(event["title"])}</a></h3>'
                        f'<p>{esc(event["summary"])}</p>{report}</article>')
        sections.append(f'<section><h2>{heading}</h2>{"".join(rows)}</section>')
    return '<h1>Updates</h1><p><a href="feed.xml">Subscribe to the Atom feed</a></p>' + "".join(sections)


def write_feed(path, base, events):
    ordered = sorted_events(events)
    feed_url = base + "updates/feed.xml"
    feed = ET.Element("feed", xmlns="http://www.w3.org/2005/Atom")
    ET.SubElement(feed, "id").text = feed_url
    ET.SubElement(feed, "title").text = "At Face Value updates"
    ET.SubElement(feed, "link", href=feed_url, rel="self")
    ET.SubElement(feed, "link", href=base + "updates/")
    ET.SubElement(feed, "updated").text = ordered[0]["date"] + "T00:00:00Z"
    ET.SubElement(ET.SubElement(feed, "author"), "name").text = "At Face Value"
    for event in ordered:
        entry = ET.SubElement(feed, "entry")
        url = base + event["case_path"]
        ET.SubElement(entry, "id").text = url
        ET.SubElement(entry, "link", href=url)
        ET.SubElement(entry, "title").text = event["title"]
        ET.SubElement(entry, "updated").text = event["date"] + "T00:00:00Z"
        ET.SubElement(entry, "category", term=event["kind"], label=update_label(event["kind"]))
        ET.SubElement(entry, "summary").text = event["summary"]
        if "report_path" in event:
            ET.SubElement(entry, "link", href=base + event["report_path"], rel="related")
    ET.indent(feed)
    ET.ElementTree(feed).write(path, encoding="utf-8", xml_declaration=True)


def write_data(out, base, data, versions, events):
    versions = {
        key: {"title": record["title"], "outcome": record["outcome"], "release_date": record["release_date"],
              "case_path": discovery.case_path(record), "current_case_path": f'records/{record["id"]}/', "is_current": record["is_current"],
              **({"report_path": events[key]["report_path"], "report_edition": events[key]["report_edition"]}
                 if "report_path" in events[key] else {})}
        for key, record in versions.items()
    }
    dataset = {"schema_version": 1, "base_url": base, "description": DESCRIPTION,
               "case_versions": versions, "events": events}
    if data["taxonomy"]:
        dataset["taxonomy"] = data["taxonomy"]
    if data["work_data"]:
        dataset["sources"] = data["work_data"]
    (out / "discovery.json").write_text(json.dumps(dataset, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
