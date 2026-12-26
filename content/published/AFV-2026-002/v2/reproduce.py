"""Rebuild the selected workbook branches from original Office XML caches and formulas."""
from hashlib import sha256
from math import exp, isclose, log, pi, sqrt
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

path = Path(__file__).resolve().parents[1] / "Sources/Economic-Evaluation-of-Restorative-Justice-Model.xlsx"
digest = sha256(path.read_bytes()).hexdigest()
assert digest == "2ce283285e95c438bafe001dbb40b3d480fccff9b4eac436361be87c84f99962"
spreadsheet = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
relationship = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
with ZipFile(path) as book:
    links = {node.get("Id"): node.get("Target").lstrip("/")
             for node in ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))}
    sheets = {}
    for sheet in ET.fromstring(book.read("xl/workbook.xml")).iter(spreadsheet + "sheet"):
        target = links[sheet.get(relationship + "id")]
        target = target if target.startswith("xl/") else "xl/" + target
        sheets[sheet.get("name")] = {
            cell.get("r"): cell for cell in ET.fromstring(book.read(target)).iter(spreadsheet + "c")
        }


def read(sheet, cell, field="v"):
    node = sheets[sheet][cell].find(spreadsheet + field)
    return float(node.text) if field == "v" else node.text


pathway = "RJ_pathway"
assessed, intervened, direct_share = [read(pathway, f"E{i}") for i in range(4, 7)]
direct = assessed * intervened * direct_share
indirect = assessed * intervened * (1 - direct_share)
ref_hours, assessment_hours, direct_hours, indirect_hours = [
    read(pathway, f"E{i}") for i in range(7, 11)]
facilitator, manager, assessment_extra = [read(pathway, f"E{i}") for i in range(28, 31)]
cost = ((facilitator + .2 * manager)
        * (ref_hours + assessed * assessment_hours + direct * direct_hours + indirect * indirect_hours)
        + assessed * .25 * assessment_extra)
reoffending = "Reoffending_inputs"
benefits = "Overall savings and benefits"
baselines = [read(reoffending, f"C{i}") for i in range(595, 613)]
units = [read(benefits, f"AI{i}") for i in [*range(20, 31), *range(35, 42)]]
d = read(reoffending, "C473")
multiplier = exp(d * pi / sqrt(3))
assert isclose(multiplier, read(reoffending, "C475"))
assert read("Economics", "B3") == 0
assert "C595-M595" in read(reoffending, "R595", "f")
assert isclose(read(reoffending, "M595"), baselines[0] * multiplier)
count = sum(baselines) * direct * (1 - multiplier)
benefit = sum(n * u for n, u in zip(baselines, units, strict=True)) * direct * (1 - multiplier)
assert all(isclose(result, read("Cost-benefit", cell)) for cell, result in
           zip(("D4", "G4", "I4"), (cost, benefit, benefit/cost), strict=True))
print("Workbook SHA-256:", digest)
print(f"Workbook d={d}, multiplier={multiplier:.9f}, direct share per referral={direct:.6f}")
print(f"Per referral: cost={cost:.8f}, benefits={benefit:.8f}, BCR={benefit/cost:.8f}")
article_multiplier = exp(-.185 * pi / sqrt(3))
for label, rate_multiplier, discount in (
    ("Table 3 effect only", article_multiplier, 0),
    ("3.5% year-end discount only", multiplier, .035),
    ("Both published inputs, year-end convention", article_multiplier, .035),
):
    scenario = benefit * (1-rate_multiplier)/(1-multiplier)/(1+discount)/cost
    print(f"{label}: {scenario:.8f}")
rows = (20.90, .63, .96, 32.00, 13.28)
print(f"Table 8 row sum={sum(rows):.2f}; workbook count per 100={100*count:.8f}; printed=74.25")
print(f"Table 9 cost -50% gives {benefit/(cost*.5):.5f}; +50% gives {benefit/(cost*1.5):.5f}")

# Shapland et al. Figure 2.6: seven JRC trial ORs with 95% confidence limits.
jrc = ((.925, .433, 1.975), (.825, .475, 1.431), (.610, .372, 1.002),
       (.694, .283, 1.704), (.545, .185, 1.607), (.770, .368, 1.612),
       (.638, .261, 1.560))
weights = [(3.92/log(high/low))**2 for _, low, high in jrc]
pooled_odds = exp(sum(w * log(row[0]) for w,row in zip(weights,jrc,strict=True)) / sum(weights))
print(f"Shapland Figure 2.6 fixed effect from seven displayed trials: {pooled_odds:.6f}")
print(f"Strang Figures 1, 2, 3 back-transforms: "
      f"{[round(exp(d*pi/sqrt(3)), 6) for d in (-.155,-.163,-.185)]}")
print(f"Northumbria court assault: reverse converted {exp(-.333*pi/sqrt(3)):.6f}; "
      f"Shapland Figure 2.6 {jrc[4][0]:.3f}; Table 2.3 ratio {.82/2.08:.6f}")
