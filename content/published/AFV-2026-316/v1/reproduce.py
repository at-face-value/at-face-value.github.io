"""Check the original Sport England MOVES v3 workbook without running Excel.
Usage: python reproduce.py <path-to-publisher-workbook.xlsm>
"""
import argparse
import hashlib
from decimal import Decimal as D
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("workbook", type=Path)
workbook = parser.parse_args().workbook
expected = "a8b98e4acd10fe5e545113c8b1f9b83964613d544323a7ba0e10f2595cc2e4d5"
assert hashlib.sha256(workbook.read_bytes()).hexdigest() == expected
ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
office_rel = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"

with ZipFile(workbook) as book:
    rels = {item.attrib["Id"]: item.attrib["Target"]
            for item in ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))}
    specs = ET.fromstring(book.read("xl/workbook.xml")).find("s:sheets", ns)
    def read_sheet(name):
        spec, = [element for element in specs if element.attrib["name"] == name]
        target = rels[spec.attrib[office_rel]]
        path = target.lstrip("/") if target.startswith("/") else "xl/" + target
        node = ET.fromstring(book.read(path))
        return {cell.attrib["r"]: cell for cell in node.findall(".//s:c", ns)}

    outcomes = read_sheet("Outcomes")
    simulation = read_sheet("PSA simulations")

def percentile(values, proportion):
    position = (len(values)-1)*proportion
    lower = int(position)
    fraction = position-lower
    return values[lower] + fraction*(values[lower+1]-values[lower])

for name, col, target in (("Financial ROI", "BI", "K46"), ("QALY ROI", "BJ", "K54")):
    series = sorted(D(simulation[f"{col}{row}"].findtext("s:v", namespaces=ns))
                    for row in range(11,1011))
    low, high = [percentile(series, rate) for rate in (D(".025"), D(".975"))]
    formula = outcomes[target].findtext("s:f", namespaces=ns)
    assert f"${col}$45" in formula and f"${col}$6" in formula
    assert f"$%s$5" % col not in formula
    print(f"{name}, cell {target}: {formula}")
    for row, expected_value in ((5, low), (6, high)):
        cached = D(simulation[f"{col}{row}"].findtext("s:v", namespaces=ns))
        assert abs(cached - expected_value) < D("1e-12")
    single_draw = D(simulation[f"{col}45"].findtext("s:v", namespaces=ns))
    assert abs(single_draw-low) > 1
    assert low > 1
    print(f"  1,000 draws. Displayed: {single_draw:.2f} to {high:.2f}. Rebuilt: {low:.6f} to {high:.6f}")

