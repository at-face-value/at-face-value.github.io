"""AFV-2026-038: arithmetic from official June 2026 report Tables 5.1, 5.2, 8.2.

The official PDF is cited in the note and is not redistributed. Values below
are printed NZ$ millions; nested subrows must not be summed a second time.
"""

from decimal import Decimal as D

futures = {
    3: {"core": [416, 62, 17, 15, 0, 825], "supp": [416, 35, 17, 15, 0, 464, 305], "core_total": 1335, "supp_total": 1640, "cost": 2098, "bcr": D("0.78")},
    4: {"core": [423, 62, 17, 15, 0, 833], "supp": [423, 35, 17, 15, 0, 473, 181], "core_total": 1351, "supp_total": 1532, "cost": 1629, "bcr": D("0.94")},
    5: {"core": [426, 61, 18, 15, 0, 816], "supp": [426, 34, 18, 15, 0, 455, 322], "core_total": 1336, "supp_total": 1657, "cost": 2448, "bcr": D("0.68")},
}

for future, x in futures.items():
    core_rows = sum(x["core"])
    supp_rows = sum(x["supp"])
    gap = x["supp_total"] - supp_rows
    service = x["supp"][-1]
    core_plus_service = x["core_total"] + service
    total_bcr = D(x["supp_total"]) / D(x["cost"])
    conditional_bcr = D(supp_rows) / D(x["cost"])
    response_change = x["core"][1] - x["supp"][1]
    damage_change = x["core"][5] - x["supp"][5]
    assert abs(core_rows - x["core_total"]) <= 1
    assert gap > 4  # seven integer-rounded components plus total: <= NZ$4m
    assert abs(core_plus_service - x["supp_total"]) <= 1
    assert total_bcr.quantize(D("0.01")) == x["bcr"]
    print(f"F{future}: Table 5.2 rows={supp_rows}, printed total={x['supp_total']}, gap={gap} NZ$m")
    print(f"    Table 5.1 core={x['core_total']}; service={service}; core+service={core_plus_service} NZ$m")
    print(f"    lower response/property rows by {response_change}+{damage_change}={response_change+damage_change} NZ$m")
    print(f"    BCR from printed total={total_bcr:.4f}; conditional listed-row BCR={conditional_bcr:.4f}")

print("Conditional listed-row BCRs are not corrected model estimates.")
