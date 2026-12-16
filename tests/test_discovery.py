import json
from pathlib import Path
import tempfile
import unittest

import browse
import build
import discovery


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.source = {"label": "Released source", "url": "https://example.org/version"}
        self.records = {
            "AFV-2026-001": [{"id": "AFV-2026-001", "version": version, "sources": [self.source]}
                             for version in (1, 2)],
            "AFV-2026-002": [{"id": "AFV-2026-002", "version": 1, "sources": [self.source]}],
        }
        self.current = "AFV-2026-001/v2"
        self.historical = "AFV-2026-001/v1"
        self.other = "AFV-2026-002/v1"

    def write(self, name, data):
        (self.directory / name).write_text(json.dumps(data), encoding="utf-8")

    def load(self):
        return discovery.load(self.directory, self.records, build.validate_text, build.validate_links)

    def work_data(self):
        link = dict(self.source, role="audited", format="PDF", status="matched", work_key="verified-work")
        return {
            "schema_version": 1,
            "baseline_commit": "a" * 40,
            "checked_on": "2026-12-16",
            "cases": {self.current: [link], self.other: [dict(link, role="corroborating")]},
            "works": {"verified-work": {
                "title": "Verified work",
                "url": self.source["url"],
                "identifiers": [{"type": "doi", "value": "10.1234/example"}],
                "provenance": [{"provider": "Publisher", "url": self.source["url"],
                                "retrieved_on": "2026-12-16", "match": "Verified edition"}],
            }},
        }

    def test_taxonomy_preserves_exact_version_and_unknown_values(self):
        taxonomy = {
            "schema_version": 1,
            "codebook_version": "1.0.0",
            "dataset_date": "2026-12-16",
            "facets": {axis: [{"id": "unknown", "label": "Unclear"},
                              {"id": "classified", "label": "Classified"}] for axis in discovery.FACETS},
            "cases": {self.current: {"topic": ["unknown"], "mechanism": []}},
        }
        self.write("taxonomy.json", taxonomy)
        data = self.load()
        self.assertEqual(data["assignments"][self.current], {"topic": ["unknown"], "mechanism": []})
        self.assertNotIn(self.historical, data["assignments"])
        for invalid in (["unrecognised"], ["classified", "classified"], ["unknown", "classified"]):
            taxonomy["cases"][self.current]["topic"] = invalid
            self.write("taxonomy.json", taxonomy)
            with self.assertRaisesRegex(ValueError, "Invalid taxonomy assignment"):
                self.load()

    def test_work_links_require_exact_source_and_checked_role(self):
        data = self.work_data()
        self.write("works.json", data)
        loaded = self.load()["work_data"]
        self.assertEqual(set(browse.work_groups(loaded)["verified-work"]), {self.current, self.other})
        self.assertEqual(set(browse.work_groups(loaded, checked_only=True)["verified-work"]), {self.current})
        self.assertNotIn(self.historical, loaded["cases"])
        data["cases"][self.other][0]["role"] = "alternate"
        self.write("works.json", data)
        self.assertEqual(set(browse.work_groups(self.load()["work_data"], checked_only=True)["verified-work"]), {self.current})
        alternate_url = "https://example.org/alternate-format"
        self.records["AFV-2026-002"][0]["sources"].append({"label": "Alternative format", "url": alternate_url})
        with self.assertRaisesRegex(ValueError, "Missing audited work source URL"):
            self.load()
        data["cases"][self.other].append(dict(data["cases"][self.other][0], role="audited", url=alternate_url))
        self.write("works.json", data)
        self.assertEqual(set(browse.work_groups(self.load()["work_data"], checked_only=True)["verified-work"]),
                         {self.current, self.other})
        data["cases"][self.other].append(data["cases"][self.other][-1])
        self.write("works.json", data)
        with self.assertRaisesRegex(ValueError, "Duplicate audited work source URL"):
            self.load()
        data["cases"][self.other].pop()
        data["cases"][self.other][0]["url"] = "https://example.org/different-version"
        self.write("works.json", data)
        with self.assertRaisesRegex(ValueError, "source not linked"):
            self.load()

    def test_matched_source_can_link_a_distinct_public_archive(self):
        data = self.work_data()
        source = data["cases"][self.other][0]
        archive_url = "https://example.org/archive/version#page=7"
        source["archive_url"] = archive_url
        self.write("works.json", data)
        loaded = self.load()["work_data"]
        rendered = browse.case_sources(loaded["cases"][self.other], loaded["works"], set())
        self.assertIn('<h3>Supporting sources</h3>', rendered)
        self.assertIn(f'href="{self.source["url"]}"', rendered)
        self.assertIn(f'href="{archive_url}">Archived copy</a>', rendered)
        for url, error in ((source["url"], "distinct URL"), ("http://example.org/archive", "public HTTPS")):
            with self.subTest(url=url):
                source["archive_url"] = url
                self.write("works.json", data)
                with self.assertRaisesRegex(ValueError, error):
                    self.load()
        source["archive_url"] = archive_url
        source["status"] = "unresolved"
        del source["work_key"]
        self.write("works.json", data)
        with self.assertRaisesRegex(ValueError, "matched work"):
            self.load()

    def test_work_metadata_rejects_unapproved_author_fields(self):
        data = self.work_data()
        data["works"]["verified-work"]["authors"] = ["Synthetic individual"]
        self.write("works.json", data)
        with self.assertRaisesRegex(ValueError, "Expected discovery fields"):
            self.load()

    def test_openalex_work_ids_are_valid_and_unique(self):
        data = self.work_data()
        work = data["works"]["verified-work"]
        for invalid in ("A123", "W0", "https://openalex.org/W123"):
            work["identifiers"] = [{"type": "openalex", "value": invalid}]
            self.write("works.json", data)
            with self.assertRaisesRegex(ValueError, "Invalid or repeated OpenAlex work ID"):
                self.load()
        work["identifiers"] = [{"type": "openalex", "value": "W123"}]
        self.write("works.json", data)
        self.assertEqual(self.load()["work_data"], data)
        data["works"]["duplicate"] = dict(work)
        self.write("works.json", data)
        with self.assertRaisesRegex(ValueError, "Invalid or repeated OpenAlex work ID"):
            self.load()

    def test_updates_use_the_report_edition_specific_to_the_case(self):
        for record in self.records["AFV-2026-001"]:
            record.update(title="Verification", release_date="2026-12-16", scope="Checked scope")
        original = {"sha256": "original", "path": "records/AFV-2026-001/v1/", "printed_version": "1", "case_version": 1}
        family = {"AFV-2026-001": self.records["AFV-2026-001"]}
        reports = {("AFV-2026-001", 1): original, ("AFV-2026-001", 2): original}
        summary = {self.current: {"kind": "case_revision", "summary": "Case-only update."}}
        events = discovery.events(family, reports, summary)
        self.assertEqual(events[self.current]["case_path"], "records/AFV-2026-001/v2.html")
        self.assertEqual(events[self.current]["report_path"], original["path"])
        self.assertEqual(events[self.current]["kind"], "case_revision")
        summary[self.current]["kind"] = "report_revision"
        with self.assertRaisesRegex(ValueError, "distinct published report edition"):
            discovery.events(family, reports, summary)
        summary[self.current]["kind"] = "author_response"
        with self.assertRaisesRegex(ValueError, "newly recorded response text"):
            discovery.events(family, reports, summary)
        family["AFV-2026-001"][1]["author_response"] = "A substantive response was received."
        self.assertEqual(discovery.events(family, reports, summary)[self.current]["kind"], "author_response")
        reports["AFV-2026-001", 2] = dict(original, sha256="revised", case_version=2, printed_version="2")
        with self.assertRaisesRegex(ValueError, "same report"):
            discovery.events(family, reports, summary)
        summary[self.current]["kind"] = "report_revision"
        self.assertEqual(discovery.events(family, reports, summary)[self.current]["kind"], "report_revision")


if __name__ == "__main__":
    unittest.main()
