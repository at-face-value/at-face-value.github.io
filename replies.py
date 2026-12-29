from datetime import date
from hashlib import sha256
from html import escape
import json
from urllib.parse import urlsplit

SERVICE = "https://afv-author-replies.sergei-v-alexeev.workers.dev"

policy = """<h2 id="right-of-reply">Right of reply</h2>
<p>Authors and responsible project teams can publish a signed response beside any AFV finding, including a disagreement. You can respond for yourself or for a group that has authorised you to speak for it.</p>
<h3>How to reply</h3>
<p>On the current record, choose “Write a signed reply” where available. Enter your listed author or project email. We match it to the named contributor for that work and send a one-time code. Choose the version you reviewed and the finding or section you address, or choose the whole record. You can open the exact target before confirming. Check the byline, capacity, text and any supporting pages. Your reply remains on the current record with a link to the target you selected. Your signed statement appears automatically, without prior editorial approval. Verification establishes access to a matched mailbox. It does not establish agreement among coauthors or AFV endorsement.</p>
<p>You may add one PDF of up to five pages and 8 MB. Your browser converts each page to a colour image. Check fine details before publishing. Text in the PDF is no longer selectable and embedded links are inactive. Include essential figures and references in your statement for accessibility. The original file is not uploaded. Publish only material you are entitled to share and omit private information.</p>
<p>If your address has changed, you are missing from the list or you represent a responsible institution, <a href="https://afv-author-replies.sergei-v-alexeev.workers.dev/verify.html">request verification</a>. The record link fills in the ID. Confirm your current mailbox with a code. For a change of address, you can also verify the previously listed mailbox. A verified project contact can respond under its assigned team label. Confirm that you have authority to speak for the team. An email domain alone cannot establish that authority.</p>
<p>If we cannot match you automatically, provide public evidence of your role. We keep the request private for up to 90 days. Return to the same form and verify the same address to check progress. A pending request cannot publish. No statement is posted until you review and explicitly approve it.</p>
<h3>Verification and privacy</h3>
<p>Cloudflare runs the reply service and stores the author name, a keyed match for the email address, the statement, date, record version and any submitted pages. For unmatched requests we store the email, proposed byline, role and supporting evidence privately for review. Approved matches retain the byline and a keyed address match. Resend processes the email address to deliver the code. Addresses are not displayed. We limit requests to prevent abuse. Replies are public and may be indexed or copied.</p>
<p>We publish relevant disagreement verbatim. Each verified author can publish up to three times per record per UTC day, including revisions. For statements over 600 characters, expand the preview to read the full reply or AFV response. The register shows current wording and links to the finding and record version addressed. Verify the same address and select the exact statement to revise it. Include a PDF again if it should accompany the revised wording. Earlier wording and its files remain available unless restricted. Report impersonation, private information, rights concerns or abuse via the contact link. We may restrict such content, explaining why where possible. AFV summaries and responses are labelled separately. Corrections to our own findings require a new record version.</p>"""

def validate(entries, records):
    if not isinstance(entries, list):
        raise ValueError("Expected a list of public replies")
    seen = set()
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
        identity = json.dumps(item, sort_keys=True)
        if identity in seen:
            raise ValueError("Duplicate legacy statement needs an explicit identity")
        seen.add(identity)
    return entries

def section(record, entries, versions=()):
    cid = escape(record["id"])
    versions = versions or [record]
    editions = [dict(version=v["version"], digest=v.get("_record_digest")) for v in versions]
    data = escape(json.dumps(editions), quote=True)
    result = ['<section class="record-section reply"><h2 id="author-response">Right of reply</h2>']
    if record.get("author_response"):
        result.append('<h3 id="correspondence">AFV summary of correspondence</h3><p>'+escape(record["author_response"])+'</p>')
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
        if item["record"] != record["id"]:
            continue
        title = {"reply":"Author reply", "revision":"Revised author reply", "followup":"AFV follow-up"}[item["kind"]]
        stamp = date.fromisoformat(item["date"]).strftime("%d %B %Y").lstrip("0")
        v = item["version"]
        legacy_id = sha256(json.dumps(item, sort_keys=True).encode()).hexdigest()[:24]
        relation = {"revision":" · Predecessor unknown", "followup":" · Answered wording unknown"}.get(item["kind"], "")
        result.append(f'<article id="reply-static-{legacy_id}" class="statement" data-kind="{item["kind"]}"><h3>{title}</h3><p class="small"><strong>{escape(item["name"])}</strong> · {stamp} · <a href="v{v}.html">Version {v}</a> · Finding unspecified{relation}</p><p class="verbatim">{escape(item["text"])}</p>')
        if item.get("url"):
            result.append(f'<p><a href="{escape(item["url"], quote=True)}">Read the independent statement</a></p>')
        result.append('</article>')
    result.append(f'<div id="signed-replies" data-id="{cid}" data-version="{int(versions[-1]["version"])}" data-editions="{data}"></div>')
    result.append(f'<p class="small" id="plain-replies"><a href="{SERVICE}/read?id={cid}">Read signed replies without JavaScript</a></p>')
    result.append(f'<p class="small register-actions"><span id="direct-reply" hidden><a href="{SERVICE}/respond.html?id={cid}" rel="noreferrer">Write a signed reply</a> · </span><a href="{SERVICE}/verify.html?id={cid}" rel="noreferrer">Request author verification</a> · <a href="../../methodology.html#right-of-reply">How to reply</a></p>')
    result.append('<script src="../../static/statement.js" defer></script><script src="../../static/register.js" defer></script></section>')
    return "".join(result)

