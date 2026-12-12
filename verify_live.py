"""Verify the deployed current record pages and PDFs against release manifests."""
from pathlib import Path
from urllib.request import urlopen
import argparse
import hashlib
import html

import build


def fetch(url: str, timeout: float) -> bytes:
    with urlopen(url, timeout=timeout) as response:
        if response.status != 200:
            raise ValueError(f"HTTP {response.status}: {url}")
        return response.read()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="https://at-face-value.github.io/")
    parser.add_argument("--timeout", type=float, default=20)
    parser.add_argument("--ids", nargs="*", help="Only verify these public record IDs")
    args = parser.parse_args()
    base = args.base_url.rstrip("/")
    records = build.read_releases(build.ROOT / "content" / "published")
    if args.ids:
        unknown = set(args.ids) - set(records)
        if unknown:
            parser.error(f"Unknown public record IDs: {', '.join(sorted(unknown))}")
        records = {cid: records[cid] for cid in args.ids}
    for cid, versions in records.items():
        current = versions[-1]
        page_url = f"{base}/records/{cid}/"
        page = fetch(page_url, args.timeout).decode("utf-8")
        if cid not in page or current["title"] not in html.unescape(page):
            raise ValueError(f"Live page does not match current release: {cid}")
        folder = build.ROOT / "content" / "published" / cid / f'v{current["version"]}'
        for path in current["_artifact_paths"]:
            if path.suffix.lower() != ".pdf":
                continue
            url = f'{base}/records/{cid}/v{current["version"]}/{path.name}'
            actual = hashlib.sha256(fetch(url, args.timeout)).hexdigest()
            expected = build.read_json(folder / "manifest.json")["artifacts"][path.name]
            if actual != expected:
                raise ValueError(f"Live PDF hash mismatch: {cid}")
        print(f"{cid} v{current['version']}: page and PDF verified")
    print(f"Live verification complete: {len(records)} current records")


if __name__ == "__main__":
    main()
