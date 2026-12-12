"""AFV-2026-051 v1: verify Oklahoma I-35 FY2026 BCA Table 7.

Requires only Python's standard library. Optionally pass the official ODOT
`BCA Calculations.xlsx` path to recheck its cached Results worksheet cells.
The workbook is not redistributed with this script or recalculated here.
"""
from decimal import Decimal as D
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

printed_costs_m = [D(x) for x in ("24.25", ".38", "19.4", "1.94", "40.12", "56.04")]
printed_total_cost_m = D("124.86")
printed_time_parts_m = [D(x) for x in ("51.37", "46.07", "98.09")]
printed_time_total_m = D("195.3")
print("Table 7 printed component costs ($m):", sum(printed_costs_m))
print("Table 7 reported total cost ($m):", printed_total_cost_m)
print("Printed cost component/total gap ($m):", sum(printed_costs_m) - printed_total_cost_m)
print("Table 7 travel-time component sum ($m):", sum(printed_time_parts_m))
print("Table 7 reported travel-time total ($m):", printed_time_total_m)
print("Printed travel-time gap ($m):", sum(printed_time_parts_m) - printed_time_total_m)
assert sum(printed_costs_m) == D("142.13")
assert sum(printed_time_parts_m) == D("195.53")

if len(sys.argv) > 1:
    path = Path(sys.argv[1])
    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read("xl/worksheets/sheet11.xml"))
    cells = {}
    for cell in root.findall(".//{*}sheetData/{*}row/{*}c"):
        value = cell.find("{*}v")
        if value is not None and value.text and cell.get("t") not in ("s", "str", "inlineStr"):
            cells[cell.get("r")] = D(value.text)
    million = D(1000000)
    for label, col in (("New I-35 ramp", "C"), ("I-35 northbound railroad bridge", "E")):
        benefit, cost = cells[f"{col}17"], cells[f"{col}18"]
        print(label, "workbook benefit/cost ($m):", benefit/million, cost/million)
        print(label, "workbook BCR/NPV ($m):", benefit/cost, (benefit-cost)/million)
        assert abs(benefit/cost-cells[f"{col}19"]) < D("0.0000001")
        assert abs(benefit-cost-cells[f"{col}20"]) < D("0.01")
    costs = sum(cells[f"{col}18"] for col in "CDEFGH")
    print("Workbook six costs and total ($m):", costs/million, cells["I18"]/million)
    print("Workbook travel-time total ($m):", cells["I7"]/million)
    print("Workbook total benefits/costs/BCR/NPV:", cells["I17"], cells["I18"],
          cells["I17"]/cells["I18"], cells["I17"]-cells["I18"])
    assert abs(costs-cells["I18"]) < D("0.01")
    assert abs(sum(cells[f"{col}7"] for col in "CDEFGH")-cells["I7"]) < D("0.01")
    assert abs(cells["I17"]/cells["I18"]-cells["I19"]) < D("0.0000001")
    assert abs(cells["I17"]-cells["I18"]-cells["I20"]) < D("0.01")
