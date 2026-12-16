"""Reproduce AFV-2026-082 from the FY2026 publisher workbook.

Run: python release_v1.py path/to/bca_calculations.xlsx
https://www.alleganroads.org/uploads/4/8/8/5/488583/bca_calculations.xlsx
Narrative Table 5-29 at https://www.alleganroads.org/uploads/4/8/8/5/488583/bca_narrative.pdf
"""
import argparse
from hashlib import sha256
from math import fsum, isclose
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HASH = "d16a224c9c98388498848e214125e9a9befa3aeaafdaf3137d8e71674ed6b93e"

def cells(book, sheet):
    root = ET.fromstring(book.read(f"xl/worksheets/sheet{sheet}.xml"))
    return {c.get("r"): c for c in root.findall(".//{*}c")}

def value(sheet, address):
    return float(sheet[address].findtext("{*}v"))

def formula(sheet, address):
    return sheet[address].findtext("{*}f")

def main(path):
    assert sha256(path.read_bytes()).hexdigest() == HASH
    with ZipFile(path) as book:
        summary = cells(book, 20)
        final = cells(book, 21)
        memo = cells(book, 22)
    total = fsum(value(memo, f"D{row}") for row in range(5, 12))
    assert formula(memo, "D12") == "SUM(D5:D11)"
    assert isclose(total, value(memo, "D12"))
    assert isclose(total, value(final, "B5"))
    travel = value(memo, "D5")
    maintenance = value(memo, "D6")
    published = 9_195_094
    assert round(total - travel) == published
    assert round(total - maintenance) != published
    capital = value(final, "B6")
    assert isclose(capital, value(summary, "C56"))
    printed_lines = (6_457_636, 3_993_142, 2_801_115, 2_158_180, 136_308, 65_026, 41_323)
    print(f"Narrative Table 5-29 discounted line sum: USD {sum(printed_lines):,}")
    print(f"Workbook discounted benefit total: {total:,.2f}")
    print(f"Discounted travel time: {travel:,.2f}; O&M saving: {maintenance:,.2f}")
    print(f"Without travel time: {total-travel:,.2f}; without O&M: {total-maintenance:,.2f}")
    print(f"Narrative Table 5-29 discounted total: {published:,}")
    for label, benefits in (("Workbook / Table 5-33", total), ("With Table 5-29 total", published)):
        print(f"{label}: capital {capital:,.2f}; NPV {benefits-capital:,.2f}; BCR {benefits/capital:.6f}")
    assert isclose(total - capital, value(final, "B7"))
    assert isclose(total / capital, value(final, "B8"))
    print(f"Workbook corresponding undiscounted benefits: {value(memo, 'C12'):,.2f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    main(parser.parse_args().workbook)
