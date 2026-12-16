import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import scholarly
import build


class ScholarlyTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.cid="AFV-2026-999"
        self.config={"name":"At Face Value","base_url":"https://example.org/","descriptor":"Checks","tagline":"Example"}

    def tearDown(self):
        self.tmp.cleanup()

    def version(self,n,pdf=b"original",source=b"source"):
        folder=self.root/f"v{n}"
        folder.mkdir()
        f=folder/"technical_note.pdf";f.write_bytes(pdf)
        t=folder/"technical_note.tex";t.write_bytes(source)
        return {"id":self.cid,"version":n,"release_date":"2026-12-14","_artifact_paths":[f,t]}

    def fake_metadata(self,r,pdf):
        return {"id":self.cid,"title":"Actual report title","author":"At Face Value","abstract":"Complete abstract.",
                "references":["Author. Original paper."],"printed_version":str(r["version"]),
                "publication_date":r["release_date"],"printed_date":r["release_date"],"case_version":r["version"],
                "sha256":scholarly.digest(pdf),"source_sha256":scholarly.digest(pdf.with_suffix(".tex")),
                "pages":2,"path":f'records/{self.cid}/v{r["version"]}/',"pdf_name":pdf.name}

    def test_case_only_update_preserves_report_identity(self):
        versions=[self.version(1),self.version(2)]
        with patch.object(scholarly,"metadata",side_effect=self.fake_metadata) as checked:
            reports,by_version=scholarly.collect_reports({self.cid:versions})
        self.assertEqual(checked.call_count,1)
        self.assertEqual(len(reports[self.cid]["editions"]),1)
        self.assertIs(by_version[self.cid,1],by_version[self.cid,2])
        report=reports[self.cid]["current"]
        self.assertEqual(report["case_version"],1)
        self.assertEqual(scholarly.citation_tags(report,self.config)["citation_pdf_url"],
                         "https://example.org/records/AFV-2026-999/v1/technical_note.pdf")

    def test_new_pdf_retains_old_edition(self):
        versions=[self.version(1),self.version(2,pdf=b"new edition")]
        with patch.object(scholarly,"metadata",side_effect=self.fake_metadata):
            reports,_=scholarly.collect_reports({self.cid:versions})
        self.assertEqual(len(reports[self.cid]["editions"]),2)
        self.assertEqual(reports[self.cid]["current"]["case_version"],2)

    def test_identical_pdf_changed_source_rejected(self):
        versions=[self.version(1),self.version(2,source=b"different")]
        with patch.object(scholarly,"metadata",side_effect=self.fake_metadata):
            with self.assertRaisesRegex(ValueError,"changed/missing source"):
                scholarly.collect_reports({self.cid:versions})

    def test_new_pdf_same_printed_edition_rejected(self):
        versions=[self.version(1),self.version(2,pdf=b"new bytes")]
        def same(r,pdf):
            return dict(self.fake_metadata(r,pdf),printed_version="1")
        with patch.object(scholarly,"metadata",side_effect=same):
            with self.assertRaisesRegex(ValueError,"higher printed edition"):
                scholarly.collect_reports({self.cid:versions})

    def test_complete_tex_abstract(self):
        source=r"\AFVAbstract{Under \emph{fixed} inputs, \(1.06^t\) and \(\euro9{,}595\); A\$10 and CO\textsubscript{2}.}"
        self.assertEqual(scholarly.tex_text(scholarly.macro(source,"AFVAbstract")[0]),
                         "Under fixed inputs, 1.06ᵗ and €9,595; A$10 and CO₂.")

    def test_unsupported_metadata_syntax_fails_closed(self):
        with self.assertRaisesRegex(ValueError,"Unsupported"):
            scholarly.tex_text(r"Text \unknown{unverified}")

    def test_citation_tags_only_on_report_page(self):
        r=self.version(1)
        report=self.fake_metadata(r,r["_artifact_paths"][0])
        tags=scholarly.citation_tags(report,self.config)
        self.assertEqual(tags["citation_title"],"Actual report title")
        self.assertEqual(tags["citation_author"],"At Face Value")
        self.assertNotIn("citation_doi",tags)
        page=build.page(self.config,"Title","<h1>Report</h1>",citation=tags)
        self.assertIn('name="citation_author" content="At Face Value"',page)
        ordinary=build.page(self.config,"Case","<h1>Case</h1>")
        self.assertNotIn('name="citation_',ordinary)


    def test_bibtex_uses_collective_author_and_specific_edition(self):
        version = self.version(2)
        report = dict(self.fake_metadata(version, version["_artifact_paths"][0]),
                      title="US costs & QALYs in NICE")
        text = scholarly.bibtex(report, self.config)
        self.assertIn("@techreport{AFV-2026-999-v2,", text)
        self.assertIn("author = {{At Face Value}}", text)
        self.assertIn(r"title = {{US costs \& QALYs in NICE}}", text)
        self.assertIn("edition = {2}", text)
        self.assertIn("number = {AFV-2026-999}", text)
        self.assertIn("url = {https://example.org/records/AFV-2026-999/v2/}", text)
        self.assertNotIn("doi =", text)


if __name__=="__main__":unittest.main()
