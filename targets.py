"""Emit SQL for reviewed, manifest-verified editions. No database or network access."""
from pathlib import Path
import build

def sections(record):
    for key, label in build.REPLY_SECTIONS:
        if key in record:
            yield key.replace("_", "-"), label
    if build.has_attribution(record):
        yield "causal-attribution", "Causal attribution"

def catalogue(records, root):
    for work, versions in records.items():
        for r in versions:
            n = r["version"]
            digest = r["_record_digest"]
            if digest != build.sha(root / work / f"v{n}" / "record.json"):
                raise ValueError("Record changed after validation")
            for key, label in [("", "Whole record"), *sections(r)]:
                # IDs are validated by read_releases. Labels and keys are constants.
                yield (f"INSERT INTO release_target VALUES('{work}',{n},'{digest}','{key}','{label}') "
                       "ON CONFLICT(work,version,finding) DO UPDATE SET digest=excluded.digest "
                       "WHERE digest<>excluded.digest OR label<>excluded.label;")

if __name__ == "__main__":
    source = Path(__file__).resolve().parent / "content" / "published"
    for statement in catalogue(build.read_releases(source), source):
        print(statement)
