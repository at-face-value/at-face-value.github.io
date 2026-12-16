from decimal import Decimal as D

# RPS, Inishbofin F05, Tables 10.16-10.20 and Appendix D.
# Appendix D shows the maintenance inputs for Options 5 and 7 to a third decimal.
rate = D("1.04")
rows = [
    (5, "1532152.25", "475364.225", "1942668.79", "1693232.24",
        ("806785", "161357", "121017.75", "80678.50", "322714"), ".87"),
    (6, "367290", "367290", "684475.46", "1083946.96",
        ("222600", "44520", "33390", "22260", "44520"), "1.42"),
    (7, "1080742.25", "108074.225", "1174073.33", "1497392.47",
        ("584185", "116837", "87627.75", "58418.50", "233674"), "1.14"),
]
for option, initial, periodic, table_cost, benefit, cost_row, sensitivity in rows:
    initial, periodic, table_cost, benefit, sensitivity = map(
        D, (initial, periodic, table_cost, benefit, sensitivity)
    )
    subtotal, general, contingency, fee, optimism = map(D, cost_row)
    pv = initial + sum(periodic/rate**year for year in (15, 30))
    late = periodic/rate**45
    assert abs(pv-table_cost) < D(".02")
    print(f"Option {option}: PV from years 0, 15, 30 is EUR {pv:,.2f}; "
          f"year 45 adds EUR {late:,.2f}")
    print(f"  BCR from appendix {benefit/table_cost:.6f}; with year 45 "
          f"{benefit/(pv+late):.6f}; sensitivity baseline {sensitivity:.2f}")
    print(f"  Printed fee {fee:,.2f}; share of displayed subtotal {fee/subtotal:.1%}; "
          f"12% fee difference EUR {subtotal*D('.12')-fee:,.2f}")
    shown_sum = subtotal+general+contingency+fee+optimism
    print(f"  Capital item sum EUR {shown_sum:,.2f}; posted capital minus sum "
          f"EUR {initial-shown_sum:,.2f}")
    if option == 5:
        print(f"  BCR changing only capital to sum of displayed items: "
              f"{benefit/(table_cost-(initial-shown_sum)):.6f}")
    rounding = D(".005")
    print(f"  Benefit interval if the sensitivity BCR is rounded at fixed printed costs: "
          f"EUR {table_cost*(sensitivity-rounding):,.2f} to "
          f"{table_cost*(sensitivity+rounding):,.2f}")
