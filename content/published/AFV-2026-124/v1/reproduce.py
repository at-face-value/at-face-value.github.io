"""Check the within-supplement QALY contrast identity for Tinelli et al.

DOI 10.1186/s12913-025-12704-x, Supplementary Material 1, Appendix 1.
Optional argument: path to publisher DOCX to verify original chart caches.
Python 3 standard library only.
"""
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
from sys import argv
from xml.etree import ElementTree as ET
from zipfile import ZipFile

def chart_values(archive, index):
    ns = {"c": "http://schemas.openxmlformats.org/drawingml/2006/chart"}
    tree = ET.fromstring(archive.read(f"word/charts/chart{index}.xml"))
    series = tree.find(".//c:ser", ns)
    labels = [entry.text for entry in series.findall("c:cat//c:pt/c:v", ns)]
    assert labels == [f"Difference {number}" for number in (1, 2, 3)]
    return tuple(D(entry.text) for entry in series.findall("c:val//c:pt/c:v", ns))

qaly = (D(".17"), D(".285"), D(".115"))
cost = (D(4600), D(1200), D(-3400))
if len(argv) == 2:
    source = Path(argv[1])
    expected = "55cc58f79b53ef714853a98470bb70c9579be58e36cccc94f46b6069d63684ff"
    assert sha256(source.read_bytes()).hexdigest() == expected
    with ZipFile(source) as archive:
        assert tuple(x.quantize(D(".001")) for x in chart_values(archive, 1)) == qaly
        assert chart_values(archive, 2) == cost

prose = (D(".29"), D(".17"), D(".12"))
assert qaly[1] - qaly[0] == qaly[2]
assert cost[1] - cost[0] == cost[2]
assert prose[1] - prose[0] == -prose[2]
for label, effect, spend in zip(("2 minus 1", "3 minus 1", "3 minus 2"), qaly, cost):
    print(f"{label}: {effect:.3f} QALYs; GBP {spend:,.0f} service-delivery cost")
print(f"Prose implies {prose[1]-prose[0]:+.2f} for 3 minus 2; prose prints {prose[2]:+.2f}")
for index in (0, 1):
    print(f"Configuration {index+2} versus 1: GBP {cost[index]/qaly[index]:,.2f} per QALY from service delivery costs alone")
