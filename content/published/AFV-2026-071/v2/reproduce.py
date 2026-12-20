import argparse
import math
import re
import statistics
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

SHEET_NAMES = (
    "Cost of restoration",
    "ESV gain  of restoration",
    "Net ESV change of restoration",
    "BCR of restration",
    "Sensitivity analysis of BCRs",
)
RELATIONSHIP_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"

def read_workbook(path):
    with ZipFile(path) as book:
        def read_xml(member):
            return ET.fromstring(book.read(member))

        strings = [
            "".join(text.text or "" for text in item.findall(".//{*}t"))
            for item in read_xml("xl/sharedStrings.xml")
        ]
        relations = {element.get("Id"): element.get("Target") for element in read_xml("xl/_rels/workbook.xml.rels")}
        data = {}
        for sheet in read_xml("xl/workbook.xml").findall(".//{*}sheet"):
            name = sheet.get("name")
            if name not in SHEET_NAMES:
                continue
            part = "xl/" + relations[sheet.get(RELATIONSHIP_ID)]
            values = {}
            for cell in read_xml(part).findall(".//{*}sheetData/{*}row/{*}c"):
                key = cell.get("r")
                value = cell.findtext("{*}v")
                if value is None:
                    continue
                values[key] = strings[int(value)] if cell.get("t") == "s" else float(value)
            data[name] = values
    return [data[name] for name in SHEET_NAMES]

def excel_column(index):
    end = chr(65 + (index - 1) % 26)
    return end if index <= 26 else chr(64 + (index - 1) // 26) + end

def main():
    parser = argparse.ArgumentParser(description="Check global benefit-cost ratios in Zhang et al. (2025) Source Data.")
    parser.add_argument("workbook", type=Path, help="Original publisher Source Data XLSX")
    cost, gross, net, ratios, sensitivity = read_workbook(parser.parse_args().workbook)
    for sheet in (cost, gross, net, ratios, sensitivity):
        assert sheet["A121"] == "Global"
    print("Last column in each triplet represents 8%. Middle represents 4.5%.")
    print("The first column is the negative-rate scenario. The source labels for that scenario differ.")
    print("Horizon, scenario, cost cell, gross/net BCR cells, global cost, gross ESV, net ESV, posted gross BCR, computed gross BCR, posted net BCR, computed net BCR, implied net denominator")
    for i in range(12):
        money_col = excel_column(28 + i)
        net_col = excel_column(4 + i)
        gross_ratio_col = excel_column(16 + i)
        cost_key = money_col + "121"
        net_key = net_col + "121"
        gross_ratio_key = gross_ratio_col + "121"
        c, b, n = cost[cost_key], gross[cost_key], net[net_key]
        display_gross, display_net = ratios[gross_ratio_key], ratios[net_key]
        print(f"{10*(1+i//3)}, {['negative', '4.5%', '8%'][i%3]}, {cost_key}, {gross_ratio_key}/{net_key}, "
              f"{c:.2f}, {b:.2f}, {n:.2f}, {display_gross:.6f}, {b/c:.6f}, {display_net:.6f}, {n/c:.6f}, {n/display_net:.2f}")
        assert math.isclose(display_gross,b/c)
        for sheet,key in ((cost,cost_key),(gross,cost_key),(net,net_key)):
            positions = [float(sheet[re.sub(r'\d+', str(row), key)]) for row in range(2,121)]
            assert math.isclose(sum(positions),sheet[key])
        if i >= 9:
            country_net = []
            valid_country_rows = []
            country_mismatches = 0
            for row in range(2,121):
                rk,ck = net_col + str(row), money_col + str(row)
                if cost[ck] == 0 or rk not in ratios:
                    continue
                country_net.append(ratios[rk])
                valid_country_rows.append(row)
                country_mismatches += not math.isclose(net[rk]/cost[ck],ratios[rk], rel_tol=1e-10)
            print(f"  Country mean {statistics.mean(country_net):.6f}, median {statistics.median(country_net):.6f}; "
                  f"mismatched individual ratios {country_mismatches} of {len(country_net)}; "
                  f"alternative (gross ESV / [restoration cost + displaced ESV]) {b/(c+b-n):.6f}; "
                  f"NPV-over-cost ratio {(n-c)/c:.6f}; sensitivity row {sensitivity[net_key]:.6f}")
            print(f"  Implied numerator {display_net*c:.2f}; net benefit less cost {n-c:.2f}; "
                  f"gross ESV less net ESV {b-n:.2f}; posted / correct ratio {display_net/(n/c):.9f}")

if __name__ == "__main__":
    main()
