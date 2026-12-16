"""Reproduce the JAXPORT EXPRESS calculations in AFV-2026-070.

Usage: python release_v1.py path/to/AppendixAJAXPORTBCABaselineandProject2022.5.15.xlsx
Official workbook: https://www.jaxport.com/wp-content/uploads/2022/05/AppendixAJAXPORTBCABaselineandProject2022.5.15.xlsx
Uses Python standard library. Annual discounting, safety claim costs and
summary arithmetic are recomputed from the official workbook's saved inputs.
"""

import argparse
from hashlib import sha256
from math import fsum, isclose
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


WORKBOOK_SHA = "f2db10dd5c703d1636c80353e9d645d7255f7f4fdf9d3f27261d44ca9458e2a8"
NS = {"main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
COLUMNS = [chr(code) for code in range(ord("I"), ord("Z") + 1)] + ["AA", "AB", "AC"]


def read_sheet(archive, number):
    root = ET.fromstring(archive.read(f"xl/worksheets/sheet{number}.xml"))
    return {cell.get("r"): cell for cell in root.findall(".//main:c", NS)}


def values(sheet, row):
    return [float(sheet[f"{col}{row}"].findtext("main:v", namespaces=NS)) for col in COLUMNS]


def value(sheet, cell):
    return float(sheet[cell].findtext("main:v", namespaces=NS))


def formula(sheet, cell):
    return sheet[cell].findtext("main:f", namespaces=NS)


def assert_close(actual, expected):
    assert isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-7), (actual, expected)


def scenario(name, benefits, costs):
    print(f"{name:29} {benefits:15,.2f} {costs:15,.2f} "
          f"{benefits-costs:15,.2f} {benefits/costs:10.6f}")


def check_jaxport(path):
    assert sha256(path.read_bytes()).hexdigest() == WORKBOOK_SHA
    with ZipFile(path) as archive:
        summary, assumptions, costs, main, safety = (
            read_sheet(archive, n) for n in (2, 3, 4, 5, 7)
        )

    years = values(summary, 2)
    offsets = [y - years[0] for y in years]
    assert years == list(range(2023, 2044))
    factors = [(1.07)**t for t in offsets]
    for calculated, workbook in zip(factors, values(assumptions, 132)):
        assert_close(calculated, workbook)

    def present_value(flows, rate=0.07):
        return fsum(flow / (1 + rate)**t for flow, t in zip(flows, offsets))

    def pv_difference(sheet, baseline_row, project_row, rate=0.07):
        return present_value(
            [b - p for b, p in zip(values(sheet, baseline_row), values(sheet, project_row))],
            rate,
        )

    base_cap = present_value(values(costs, 40))
    project_cap = present_value(values(costs, 16))
    net_cap = project_cap - base_cap
    assert_close(base_cap, value(summary, "G4"))
    assert_close(project_cap, value(summary, "G13"))
    assert_close(-net_cap, value(summary, "G23"))
    assert formula(summary, "I23") == "I4-I13"
    assert formula(summary, "G32") == "SUM(G23:G31)"
    assert formula(summary, "G35") == "G13"
    assert formula(summary, "G38") == "G32/G35"
    assert formula(summary, "G39") == "G32-G35"

    annual_safety = []
    for col in COLUMNS:
        unit_costs = [value(safety, f"D{row}") for row in range(16, 21)]
        base_safety = fsum(u * value(safety, f"{col}{row}")
                           for u, row in zip(unit_costs, range(25, 30)))
        project_safety = fsum(u * value(safety, f"{col}{row}")
                              for u, row in zip(unit_costs, range(33, 38)))
        assert_close(base_safety, value(safety, f"{col}30"))
        assert_close(project_safety, value(safety, f"{col}38"))
        annual_safety.append(base_safety - project_safety)
    assert formula(summary, "I10") == "'5_Safety'!I30"
    assert formula(summary, "I19") == "'5_Safety'!I38"
    assert formula(summary, "G29") == "SUM(I29:AC29)"
    undiscounted = fsum(annual_safety)
    discounted = present_value(annual_safety)
    assert_close(undiscounted, value(summary, "G29"))
    assert round(discounted) == 25_880_201

    non_safety_benefits = [
        pv_difference(costs, 49, 28),    # OPEX
        pv_difference(main, 27, 10),     # NOx
        pv_difference(main, 29, 12),     # PM2.5
        pv_difference(main, 31, 14),     # SOx
        pv_difference(main, 33, 16, 0.03),  # CO2
    ]
    for row, calculated in enumerate(non_safety_benefits, 24):
        assert_close(calculated, value(summary, f"G{row}"))
    other = fsum(non_safety_benefits)
    published = other + undiscounted - net_cap
    assert_close(published, value(summary, "G32"))
    assert_close(published - project_cap, value(summary, "G39"))
    assert_close(published / project_cap, value(summary, "G38"))

    print(f"JAXPORT, 2023–2043; year-zero 2023; USD at workbook conventions")
    print(f"Baseline CAPEX PV {base_cap:,.2f}; project CAPEX PV {project_cap:,.2f}")
    print(f"Safety undiscounted {undiscounted:,.2f}; safety 7% PV {discounted:,.2f}")
    print(f"PM2.5 {non_safety_benefits[2]:,.2f}; NOx {non_safety_benefits[1]:,.2f}")
    print(f"{'Scenario':29} {'Benefits':>15} {'Costs':>15} {'NPV':>15} {'BCR':>10}")
    scenario("Published", published, project_cap)
    scenario("Only safety repaired", other + discounted - net_cap, project_cap)
    scenario("Only capital repaired/gross", other + undiscounted + base_cap, project_cap)
    scenario("Only capital repaired/net", other + undiscounted, net_cap)
    scenario("Both repaired/gross", other + discounted + base_cap, project_cap)
    scenario("Both repaired/net", other + discounted, net_cap)
    scenario("Both, zero baseline CAPEX", other + discounted, project_cap)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    check_jaxport(args.workbook)
