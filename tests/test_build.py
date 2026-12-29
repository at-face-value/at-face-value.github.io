import hashlib, json, tempfile, unittest
from pathlib import Path
import subprocess
import build
import targets

class SiteTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.channel=self.root/"published"; self.channel.mkdir()
        self.config={"name":"Test review","descriptor":"Independent checks","tagline":"Example only"}
        self.css=self.root/"style.css";self.css.write_text("body { color: black; }")
    def tearDown(self):self.temp.cleanup()
    def release(self,version=1,**changes):
        r={"id":"AFV-2026-999","version":version,"title":"Synthetic example","work":"Illustrative work","release_date":"2026-12-12","outcome":"reproduced","claim":"A stated calculation","reported_result":"Illustrative result","reconstruction":"A matching illustrative calculation","scope":"Only the arithmetic","implications":"No policy conclusion","limitations":"No causal claim","sources":[{"label":"Example source","url":"https://example.org/source"}]}
        r.update(changes)
        d=self.channel/"AFV-2026-999"/f"v{version}";d.mkdir(parents=True)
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
        self.assertIn("Updated synthetic example",(out/"records/AFV-2026-999/index.html").read_text(encoding="utf-8"))
        self.assertIn("Synthetic example",(out/"records/AFV-2026-999/v1.html").read_text(encoding="utf-8"))
        self.assertTrue((out/"records/AFV-2026-999/v2.html").is_file())
        listing=(out/"records.html").read_text(encoding="utf-8")
        self.assertIn('id="record-search"',listing)
        self.assertIn('data-outcome="corrected"',listing)
        self.assertTrue((out/"static/filter.js").is_file())
        self.assertTrue((out/"static/register.js").is_file())
        for path in ("index.html", "v1.html", "v2.html"):
            page=(out/"records/AFV-2026-999"/path).read_text(encoding="utf-8")
            jumps=['href="#'+key+'"' for key in ("sources","materials","author-response")]
            self.assertEqual([page.index(link) for link in jumps],sorted(page.index(link) for link in jumps))
            sections=['id="'+key+'"' for key in ("sources","materials","author-response","versions")]
            self.assertEqual([page.index(key) for key in sections],sorted(page.index(key) for key in sections))
        sql=list(targets.catalogue(records,self.channel))
        self.assertTrue(any("'claim','Claim under review'" in statement for statement in sql))
        self.assertIn(records["AFV-2026-999"][0]["_record_digest"],sql[0])
    def test_attribution_is_visible_only_on_the_relevant_version(self):
        self.release()
        self.release(2,causal_attribution={
            "paragraphs":["Holding other benefit fixed <as stated>."],
            "comparison":[["Required benefit","£1,165,834"]],
        })
        out=self.root/"dist"
        build.build(out,self.config,build.read_releases(self.channel),self.css)
        family=out/"records/AFV-2026-999"
        for path in (family/"index.html",family/"v2.html"):
            text=path.read_text(encoding="utf-8")
            self.assertIn('<h2 id="causal-attribution">Causal attribution</h2>',text)
            self.assertIn('<th scope="row">Required benefit</th><td>£1,165,834</td>',text)
            self.assertIn('fixed &lt;as stated&gt;',text)
            self.assertLess(text.index('id="causal-attribution"'),text.index('id="limitations"'))
        self.assertNotIn('id="causal-attribution"',(family/"v1.html").read_text(encoding="utf-8"))
        self.assertIn('Causal attribution',(out/"records.html").read_text(encoding="utf-8"))

        home=out/"index.html"
        listing=out/"records.html"
        self.assertIn('href="records.html?causal=1">Explore 1 record with',home.read_text(encoding="utf-8"))
        self.assertIn('data-causal="1"',listing.read_text(encoding="utf-8"))
        self.assertIn('index.html#causal-attribution',listing.read_text(encoding="utf-8"))
        self.release(3)
        build.build(out,self.config,build.read_releases(self.channel),self.css)
        self.assertNotIn('records.html?causal=1',home.read_text(encoding="utf-8"))
        self.assertNotIn('data-causal=',listing.read_text(encoding="utf-8"))
        self.assertIn('id="causal-attribution"',(family/"v2.html").read_text(encoding="utf-8"))

    def test_signposted_finding_precedes_table_and_implication_follows(self):
        data=dict(signposts=["Claim","Causal problem","Finding","Implication"],
                  paragraphs=["One","Two","Three","Four"],comparison=[["A","1"]],caption="Cost & benefit")
        build.validate_attribution(data)
        page=build.attribution_section(data)
        self.assertIn("<caption>Cost &amp; benefit</caption>",page)
        self.assertIn("<strong>Causal problem.</strong> Two",page)
        self.assertLess(page.index("Three"),page.index("<table"))
        self.assertLess(page.index("</table>"),page.index("<strong>Implication."))
        for bad in (dict(data,signposts=["Short"]),dict(data,caption=""),dict(data,comparison=[])):
            with self.assertRaises(ValueError):build.validate_attribution(bad)
        legacy=build.attribution_section(dict(paragraphs=["Legacy"],comparison=[["A","1"]]))
        self.assertLess(legacy.index("</table>"),legacy.index("Legacy"))

    def test_attribution_rejects_private_text_and_malformed_rows(self):
        for section in (
            {"paragraphs":[]},
            {"paragraphs":["Reviewed"],"comparison":[["Required benefit"]]},
            {"paragraphs":["Reviewed"],"comparison":[["Workbook",r"C:\Users\example\test"]]},
            {"paragraphs":["Reviewed"],"extra":True},
        ):
            with self.subTest(section=section),self.assertRaises(ValueError):
                build.validate_attribution(section)

    def test_tamper(self):
        p=self.release();p.write_bytes(p.read_bytes()+b" ")
        with self.assertRaises(ValueError):build.read_releases(self.channel)
    def test_artifact(self):
        p=self.release()
        f=p.parent/"reproduce.py"; f.write_text("print(1 + 1)\\n",encoding="utf-8")
        m=p.parent/"manifest.json"
        manifest=json.loads(m.read_text(encoding="utf-8"))
        manifest["artifacts"]={f.name:hashlib.sha256(f.read_bytes()).hexdigest()}
        m.write_text(json.dumps(manifest),encoding="utf-8")
        out=self.root/"dist"
        build.build(out,self.config,build.read_releases(self.channel),self.css)
        self.assertEqual((out/"records/AFV-2026-999/v1/reproduce.py").read_bytes(),f.read_bytes())
        self.assertIn('href="v1/reproduce.py"',(out/"records/AFV-2026-999/index.html").read_text(encoding="utf-8"))
        f.write_text("modified",encoding="utf-8")
        with self.assertRaises(ValueError):build.read_releases(self.channel)
    def test_extra_file(self):
        p=self.release()
        (p.parent/"private.txt").write_text("not declared")
        with self.assertRaises(ValueError):build.read_releases(self.channel)
    def test_reader_downloads_exclude_typesetting_files(self):
        p=self.release()
        r=json.loads(p.read_text(encoding="utf-8"))
        files=["technical_note.pdf","reproduce.R","results.txt","technical_note.tex","afv-note.sty","inputs.csv"]
        r["_artifact_paths"]=[p.parent/name for name in files]
        html=build.record_body(r,[r])
        materials=html.split('<ul class="downloads">',1)[1].split("</ul>",1)[0]
        self.assertEqual(materials,
            '<li><a href="v1/technical_note.pdf">Technical note (PDF)</a></li>'
            '<li><a href="v1/reproduce.R">Verification code (R)</a></li>'
            '<li><a href="v1/results.txt">Executed results</a></li>'
            '<li><a href="v1/inputs.csv">inputs.csv</a></li>')
        self.assertNotIn("technical_note.tex",html)
        self.assertNotIn("afv-note.sty",html)
        self.assertEqual(len(r["_artifact_paths"]),len(files))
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

class HistoryTests(unittest.TestCase):
    def test_live_baseline_rejects_rewrites_and_allows_recovery(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

            def commit(message):
                git("add", ".")
                git("-c", "user.name=History test", "-c", "user.email=history@example.org",
                    "-c", "commit.gpgsign=false", "-c", "core.hooksPath=.git/test-no-hooks",
                    "commit", "--quiet", "-m", message)
                return git("rev-parse", "HEAD")

            git("init", "--quiet")
            family = root / "content/published/AFV-2026-999"
            original = family / "v1/record.json"
            original.parent.mkdir(parents=True)
            original.write_text("released", encoding="utf-8")
            live = commit("Live release")
            build.check_history(live, root)  # A rerun of an already deployed SHA.

            appended = family / "v2/record.json"
            appended.parent.mkdir()
            appended.write_text("new version", encoding="utf-8")
            commit("Append a version")
            build.check_history(live, root)

            undeclared = original.parent / "extra.txt"
            undeclared.write_text("added to an immutable version", encoding="utf-8")
            commit("Add to existing release")
            with self.assertRaisesRegex(ValueError, "extra.txt"):
                build.check_history(live, root)
            undeclared.unlink()

            original.write_text("replacement", encoding="utf-8")
            rejected = commit("Replace published bytes")
            with self.assertRaisesRegex(ValueError, "record.json"):
                build.check_history(live, root)
            (root / "unrelated").touch()
            commit("Follow-up to rejected push")
            build.check_history(rejected, root)  # Only the production baseline sees the change.
            with self.assertRaisesRegex(ValueError, "record.json"):
                build.check_history(live, root)

            original.unlink()
            commit("Delete published bytes")
            with self.assertRaisesRegex(ValueError, "record.json"):
                build.check_history(live, root)
            original.write_text("released", encoding="utf-8")
            commit("Restore exact published bytes")
            build.check_history(live, root)


if __name__=="__main__":unittest.main()

