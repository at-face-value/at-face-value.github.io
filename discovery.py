"""Validate public discovery metadata keyed to immutable verification versions."""
from datetime import date
import json
import re


FACETS = {
    "topic": "Topic or sector",
    "evaluation": "Evaluation type",
    "mechanism": "Issue mechanism",
    "context": "Analysis context",
}
UPDATE_KINDS = {
    "case_revision": "Verification update",
    "report_revision": "Technical report revision",
    "source_correction": "Source correction",
    "author_response": "Author response",
}
SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")
DOI = re.compile(r"10\.\d{4,9}/\S+", re.IGNORECASE)
OPENALEX_WORK = re.compile(r"W[1-9][0-9]*")
SOURCE_ROLES = {"audited", "alternate", "corroborating", "index", "supplement"}


def case_key(record):
    return f'{record["id"]}/v{record["version"]}'


def case_path(record):
    return f'records/{record["id"]}/v{record["version"]}.html'


def require_fields(value, required, optional=()):
    if not isinstance(value, dict) or not set(required) <= value.keys() <= set(required) | set(optional):
        raise ValueError(f"Expected discovery fields {', '.join(required)}")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate discovery field: {key}")
        result[key] = value
    return result


def validate_date(value):
    if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value:
        raise ValueError("Expected an ISO calendar date")


def read_metadata(path, required):
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        require_fields(data, ("schema_version", *required))
        if type(data["schema_version"]) is not int or data["schema_version"] != 1:
            raise ValueError("Unsupported discovery schema version")
        return data
    except ValueError as error:
        raise ValueError(f"{path.name}: {error}") from error


def load_taxonomy(data, versions, validate_text):
    validate_date(data["dataset_date"])
    validate_text(data["codebook_version"])
    require_fields(data["facets"], FACETS)
    vocabulary = {}
    for axis, terms in data["facets"].items():
        if not isinstance(terms, list) or not terms:
            raise ValueError(f"Missing taxonomy vocabulary for {axis}")
        known = set()
        for term in terms:
            require_fields(term, ("id", "label"), ("synonyms",))
            term_id = term["id"]
            if not isinstance(term_id, str) or not SLUG.fullmatch(term_id) or term_id in known:
                raise ValueError(f"Invalid or duplicate taxonomy ID in {axis}")
            known.add(term_id)
            validate_text(term["label"])
            synonyms = term.get("synonyms", [])
            if not isinstance(synonyms, list):
                raise ValueError("Expected a list of controlled synonyms")
            for synonym in synonyms:
                validate_text(synonym)
            if len({item.casefold() for item in synonyms}) != len(synonyms):
                raise ValueError(f"Duplicate synonym for {axis}/{term_id}")
        vocabulary[axis] = known

    if not isinstance(data["cases"], dict):
        raise ValueError("Expected taxonomy assignments keyed to case version")
    for key, assignments in data["cases"].items():
        if key not in versions:
            raise ValueError(f"Unknown taxonomy case version: {key}")
        require_fields(assignments, (), FACETS)
        for axis, terms in assignments.items():
            if (not isinstance(terms, list)
                    or not all(isinstance(term, str) and term in vocabulary[axis] for term in terms)
                    or len(set(terms)) != len(terms)
                    or ("unknown" in terms and len(terms) != 1)):
                raise ValueError(f"Invalid taxonomy assignment for {key} in {axis}")
    return data["facets"], data["cases"]


def load_works(data, versions, validate_text, validate_links):
    validate_date(data["checked_on"])
    if not isinstance(data["baseline_commit"], str) or not re.fullmatch(r"[0-9a-f]{40}", data["baseline_commit"]):
        raise ValueError("Invalid audited-work baseline commit")
    if not isinstance(data["works"], dict) or not isinstance(data["cases"], dict):
        raise ValueError("Expected audited works keyed to stable slugs")
    known_dois = set()
    known_openalex = set()
    for slug, work in data["works"].items():
        if not SLUG.fullmatch(slug):
            raise ValueError("Invalid audited work slug")
        require_fields(work, ("title", "url", "identifiers", "provenance"),
                       ("organization", "venue", "year"))
        validate_links([{"label": work["title"], "url": work["url"]}])
        if not isinstance(work["identifiers"], list):
            raise ValueError(f"Expected audited work identifiers: {slug}")
        for field in ("organization", "venue"):
            if field in work:
                validate_text(work[field])
        if "year" in work and not re.fullmatch(r"[0-9]{4}", str(work["year"])):
            raise ValueError(f"Invalid audited work publication year: {slug}")
        if not isinstance(work["provenance"], list) or not work["provenance"]:
            raise ValueError(f"Expected verified source provenance: {slug}")
        for reference in work["provenance"]:
            require_fields(reference, ("provider", "url", "retrieved_on", "match"), ("metadata_policy",))
            validate_links([{"label": reference["provider"], "url": reference["url"]}])
            validate_date(reference["retrieved_on"])
            validate_text(reference["match"])
            if "metadata_policy" in reference:
                validate_text(reference["metadata_policy"])
        seen = set()
        for identifier in work["identifiers"]:
            require_fields(identifier, ("type", "value"))
            validate_text(identifier["value"])
            kind, value = identifier["type"], identifier["value"]
            if not isinstance(kind, str) or not SLUG.fullmatch(kind) or (kind, value.casefold()) in seen:
                raise ValueError(f"Invalid or duplicate work identifier: {slug}")
            seen.add((kind, value.casefold()))
            if kind == "doi":
                if not DOI.fullmatch(value) or value.casefold() in known_dois:
                    raise ValueError(f"Invalid or repeated DOI: {slug}")
                known_dois.add(value.casefold())
            if kind == "openalex":
                if not OPENALEX_WORK.fullmatch(value) or value in known_openalex:
                    raise ValueError(f"Invalid or repeated OpenAlex work ID: {slug}")
                known_openalex.add(value)
    linked = set()
    for key, sources in data["cases"].items():
        if key not in versions or not isinstance(sources, list):
            raise ValueError(f"Invalid audited work case version: {key}")
        record = versions[key]
        released = {item["url"] for item in record["sources"]}
        listed = set()
        for source in sources:
            require_fields(source, ("url", "label", "role", "format", "status"),
                           ("work_key", "locator", "edition", "archive_url"))
            validate_text(source["url"])
            validate_text(source["status"])
            if source["url"] not in released:
                raise ValueError(f"Audited work source not linked in {key}")
            if source["url"] in listed:
                raise ValueError(f"Duplicate audited work source URL in {key}")
            listed.add(source["url"])
            for field in ("label", "role", "format", "locator", "edition"):
                if field in source:
                    validate_text(source[field])
            if source["role"] not in SOURCE_ROLES:
                raise ValueError(f"Unknown audited work source role in {key}")
            if source["status"] == "matched" and source.get("work_key") in data["works"]:
                linked.add(source["work_key"])
            elif source["status"] not in {"cited", "unresolved"} or "work_key" in source:
                raise ValueError(f"Invalid audited work match in {key}")
            if "archive_url" in source:
                if source["status"] != "matched" or source["archive_url"] == source["url"]:
                    raise ValueError(f"Archived source must be a distinct URL for a matched work in {key}")
                validate_links([{"label": "Archived copy", "url": source["archive_url"]}])
        if listed != released:
            raise ValueError(f"Missing audited work source URL in {key}")
    if set(data["works"]) != linked:
        raise ValueError("Every audited work needs a matched released source")
    return data


def load_updates(data, versions, validate_text):
    if not isinstance(data["cases"], dict):
        raise ValueError("Expected update summaries keyed to case version")
    for key, update in data["cases"].items():
        require_fields(update, ("kind", "summary"))
        if key not in versions or versions[key]["version"] < 2:
            raise ValueError(f"Unknown update case version: {key}")
        validate_text(update["kind"])
        if update["kind"] not in UPDATE_KINDS:
            raise ValueError(f"Unknown discovery update kind: {key}")
        validate_text(update["summary"])
    return data["cases"]


def load(data_dir, records, validate_text, validate_links):
    versions = {case_key(record): record for family in records.values() for record in family}
    taxonomy = read_metadata(data_dir / "taxonomy.json", ("dataset_date", "codebook_version", "facets", "cases"))
    works = read_metadata(data_dir / "works.json", ("baseline_commit", "checked_on", "works", "cases"))
    updates = read_metadata(data_dir / "updates.json", ("cases",))
    facets, assignments = load_taxonomy(taxonomy, versions, validate_text) if taxonomy else ({}, {})
    return {
        "facets": facets,
        "assignments": assignments,
        "taxonomy": taxonomy,
        "work_data": load_works(works, versions, validate_text, validate_links) if works else None,
        "updates": load_updates(updates, versions, validate_text) if updates else {},
    }


def events(records, report_versions, summaries):
    result = {}
    for family in records.values():
        for index, record in enumerate(family):
            key = case_key(record)
            report = report_versions.get((record["id"], record["version"]))
            if index == 0:
                kind, text = "release", record["scope"]
            else:
                previous = family[index - 1]
                old_report = report_versions.get((previous["id"], previous["version"]))
                report_revised = (report and old_report and report["sha256"] != old_report["sha256"]
                                  and report["case_version"] == record["version"])
                if key in summaries:
                    kind, text = summaries[key]["kind"], summaries[key]["summary"]
                    response = record.get("author_response", "").strip()
                    previous_response = previous.get("author_response", "").strip()
                    same_report = (report or {}).get("sha256") == (old_report or {}).get("sha256")
                    if kind == "report_revision" and not report_revised:
                        raise ValueError(f"Report revision needs a distinct published report edition: {key}")
                    if kind == "author_response" and (not response or response == previous_response
                                                       or response.casefold().startswith("no ") or not same_report):
                        raise ValueError(f"Author response update needs newly recorded response text and the same report: {key}")
                    if kind == "case_revision" and report_revised:
                        raise ValueError(f"Case-only update cannot replace a published report edition: {key}")
                    if kind == "source_correction" and all(
                        record.get(field) == previous.get(field)
                        for field in ("work", "sources", "evidence", "scope", "reported_result", "limitations")
                    ):
                        raise ValueError(f"Source correction needs a change to the released source evidence: {key}")
                elif report_revised:
                    kind, text = "report_revision", f'A revised technical report was released as edition {report["printed_version"]}.'
                else:
                    kind, text = "case_revision", "A revised verification record was released."
            result[key] = {"kind": kind, "summary": text, "date": record["release_date"],
                           "case_path": case_path(record), "title": record["title"]}
            if report:
                result[key]["report_path"] = report["path"]
                result[key]["report_edition"] = report["printed_version"]
    return result
