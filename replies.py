from datetime import date
from html import escape
from urllib.parse import urlsplit

policy = """<h2 id="right-of-reply">Right of reply</h2>
<p>Authors and responsible project teams can publish a signed response beside any AFV finding, including a disagreement. You can respond for yourself or for a group that has authorised you to speak for it.</p>
<h3>How to reply</h3>
<p>On the current record, choose “Write a signed reply” where available. Enter your listed author or project email. We match it to the named contributor for that work and send a one-time code. If several versions exist, choose the one you reviewed. You can open that exact version before confirming. Check the name, text and any supporting pages. Your reply remains on the current record with a link to the version you selected, even after later revisions. Your signed statement appears automatically, without prior editorial approval. Verification establishes access to a matched mailbox. It does not establish agreement among coauthors or AFV endorsement.</p>
<p>You may add one PDF of up to five pages and 8 MB. Your browser converts each page to a colour image. Check fine details before publishing. Text in the PDF is no longer selectable and embedded links are inactive. Include essential figures and references in your statement for accessibility. The original file is not uploaded. Publish only material you are entitled to share and omit private information.</p>
<p>If your address has changed, you are missing from the list or you represent a responsible institution, <a href="https://afv-author-replies.sergei-v-alexeev.workers.dev/verify.html">request verification</a>. The record link fills in the ID. Confirm your current mailbox with a code. For a change of address, you can also verify the previously listed mailbox. A verified project contact can respond under its assigned team label. Confirm that you have authority to speak for the team. An email domain alone cannot establish that authority.</p>
<p>If we cannot match you automatically, provide public evidence of your role. We keep the request private for up to 90 days. Return to the same form and verify the same address to check progress. A pending request cannot publish. No statement is posted until you review and explicitly approve it.</p>
<h3>Verification and privacy</h3>
<p>Cloudflare runs the reply service and stores the author name, a keyed match for the email address, the statement, date, record version and any submitted pages. For unmatched requests we store the email, proposed byline, role and supporting evidence privately for review. Approved matches retain the byline and a keyed address match. Resend processes the email address to deliver the code. Addresses are not displayed. We limit requests to prevent abuse. Replies are public and may be indexed or copied.</p>
<p>We publish relevant disagreement verbatim. Statements over 600 characters initially show the opening paragraph or an excerpt of a long opening. The same rule applies to author replies and AFV follow-ups. Expand either to read it in full. Supporting files remain visible. Further replies preserve earlier statements. Report impersonation, private information, rights concerns or abuse via the contact link. We may restrict such content, explaining why where possible. AFV summaries and follow-ups are labelled separately. Corrections to our own findings require a new record version.</p>"""

def validate(entries, records):
    if not isinstance(entries, list):
        raise ValueError("Expected a list of public replies")
    for item in entries:
        required = {"record", "version", "date", "name", "text", "kind"}
        if not required <= item.keys() <= required | {"url"}:
            raise ValueError("Only explicit public fields are allowed")
        if type(item["version"]) is not int or item["version"] not in [v["version"] for v in records.get(item["record"], [])]:
            raise ValueError("Unknown reply target")
        if item["kind"] not in ("reply", "revision", "followup") or not all(isinstance(item[k], str) and item[k].strip() for k in ("name","text")):
            raise ValueError("Invalid statement")
        date.fromisoformat(item["date"])
        if "url" in item:
            u = urlsplit(item["url"])
            if u.scheme != "https" or not u.hostname or u.username is not None:
                raise ValueError("A public HTTPS link is required")
    return entries

def section(record, entries, versions=()):
    cid = record["id"]
    result = ['<section class="record-section reply"><h2 id="author-response">Right of reply</h2>']
    if record.get("author_response"):
        result.append('<p class="eyebrow">AFV summary of correspondence</p><p>'+escape(record["author_response"])+'</p>')
        prior = [v for v in versions if v["version"] < record["version"]
                 and v.get("author_response") == record["author_response"]]
        if prior:
            first = min(prior, key=lambda v: v["version"])
            n = first["version"]
            note = f'This AFV summary first appeared in <a href="v{n}.html#author-response">Version {n}</a>.'
            if record.get("causal_attribution") and not first.get("causal_attribution"):
                note += " It predates the causal analysis added later."
            result.append('<p class="small">'+note+'</p>')
    for item in entries:
        if item["record"] != cid:
            continue
        title = {"reply":"Author reply", "revision":"Revised author reply", "followup":"AFV follow-up"}[item["kind"]]
        stamp = date.fromisoformat(item["date"]).strftime("%d %B %Y").lstrip("0")
        v = item["version"]
        result.append(f'<article class="statement" data-kind="{item["kind"]}"><h3>{title}</h3><p class="small"><strong>{escape(item["name"])}</strong> · {stamp} · <a href="v{v}.html">Version {v}</a></p><p class="verbatim">{escape(item["text"])}</p>')
        if item.get("url"):
            result.append(f'<p><a href="{escape(item["url"], quote=True)}">Read the independent statement</a></p>')
        result.append('</article>')
    result.append(f'<div id="signed-replies" data-id="{escape(cid)}" data-version="{int(record["version"])}"></div><p id="direct-reply" hidden><a href="https://afv-author-replies.sergei-v-alexeev.workers.dev/respond.html?id={escape(cid)}" rel="noreferrer">Write a signed reply</a></p><script src="../../static/statement.js" defer></script><script src="../../static/reply.js" defer></script>')
    result.append(f'<p class="small"><a href="../../methodology.html#right-of-reply">How to reply and verify authorship</a> · <a href="https://afv-author-replies.sergei-v-alexeev.workers.dev/verify.html?id={escape(cid)}">Missing address or institutional reply?</a></p></section>')
    return "".join(result)

