import hashlib, json, tempfile, unittest
from pathlib import Path
import build

class SiteTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.channel=self.root/"published"; self.channel.mkdir()
        self.config={"name":"Test review","descriptor":"Independent checks","tagline":"Example only"}
        self.css=self.root/"style.css";self.css.write_text("body { color: black; }")
    def tearDown(self):self.temp.cleanup()
    def release(self,version=1,**changes):
        r={"id":"CBA-999","version":version,"title":"Synthetic example","work":"Illustrative work","release_date":"2026-12-12","outcome":"reproduced","claim":"A stated calculation","reported_result":"Illustrative result","reconstruction":"A matching illustrative calculation","scope":"Only the arithmetic","implications":"No policy conclusion","limitations":"No causal claim","sources":[{"label":"Example source","url":"https://example.org/source"}]}
        r.update(changes)
        d=self.channel/"CBA-999"/f"v{version}";d.mkdir(parents=True)
        p=d/"record.json";p.write_text(json.dumps(r),encoding="utf-8")
        (d/"manifest.json").write_text(json.dumps({"record_sha256":hashlib.sha256(p.read_bytes()).hexdigest()}),encoding="utf-8")
        return p
    def test_empty(self):
        out=self.root/"dist"
        build.build(out,self.config,build.read_releases(self.channel),self.css)
        self.assertIn("No released records yet",(out/"records.html").read_text(encoding="utf-8"))
        self.assertTrue((out/"methodology.html").is_file())
    def test_versions(self):
        self.release(); self.release(2,title="Updated synthetic example",outcome="corrected")
        records=build.read_releases(self.channel);out=self.root/"dist"
        build.build(out,self.config,records,self.css)
        self.assertIn("Updated synthetic example",(out/"records/CBA-999/index.html").read_text(encoding="utf-8"))
        self.assertIn("Synthetic example",(out/"records/CBA-999/v1.html").read_text(encoding="utf-8"))
        self.assertTrue((out/"records/CBA-999/v2.html").is_file())
    def test_tamper(self):
        p=self.release();p.write_bytes(p.read_bytes()+b" ")
        with self.assertRaises(ValueError):build.read_releases(self.channel)
    def test_gap(self):
        self.release(2)
        with self.assertRaises(ValueError):build.read_releases(self.channel)
    def test_private_content(self):
        self.release(scope="A private path C:\\Users\\example\\documents")
        with self.assertRaises(ValueError):build.read_releases(self.channel)
    def test_unknown_field(self):
        self.release(private_notes="not allowed")
        with self.assertRaises(ValueError):build.read_releases(self.channel)
    def test_invalid_link(self):
        self.release(sources=[{"label":"Local source","url":"file:///example"}])
        with self.assertRaises(ValueError):build.read_releases(self.channel)
    def test_refuse_unrelated_output(self):
        out=self.root/"unrelated";out.mkdir()
        with self.assertRaises(ValueError):build.build(out,self.config,{},self.css)

if __name__=="__main__":unittest.main()

