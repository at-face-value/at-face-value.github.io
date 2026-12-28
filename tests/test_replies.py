import unittest
import replies

class ReplyTest(unittest.TestCase):
    def setUp(self):
        self.r = {"id":"AFV-2026-515","version":2}
        self.records = {self.r["id"]:[self.r]}
        self.item = dict(record=self.r["id"], version=2, name="Example", date="2026-12-28", kind="reply", text="a < b\nsecond line")

    def test_no_reply(self):
        body = replies.section(self.r, [])
        self.assertIn("Write a signed reply", body)
        self.assertIn("verify.html?id=AFV-2026-515",body)
        self.assertNotIn("www.alexeev.pw",body)
        self.assertIn("verify.html",replies.policy)
        self.assertNotIn("AFV summary", body)
        self.assertNotIn("Author reply", body)

    def test_distinct_signed_text(self):
        entries = [self.item, dict(self.item,kind="revision",text="Updated"),dict(self.item,kind="followup",name="AFV",text="Comment")]
        body = replies.section(dict(self.r,author_response="Prior summary"),replies.validate(entries,self.records))
        for text in ("AFV summary","Prior summary","Author reply","a &lt; b\nsecond line","Revised author reply","AFV follow-up","v2.html"):
            self.assertIn(text,body)
        self.assertNotIn("Example", replies.section(dict(self.r,id="other"),entries))

    def test_reject_invalid(self):
        for change in (dict(version=9), dict(url="javascript:bad"),dict(email="private"),dict(text=""),dict(name=""),dict(record="unknown")):
            with self.assertRaises(ValueError):
                replies.validate([dict(self.item,**change)], self.records)
