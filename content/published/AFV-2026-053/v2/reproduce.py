"""AFV-2026-053 Table 8 row and alternative-count arithmetic; stdlib only.

Inputs from NIHR PHIRST Fusion Social Navigators final report (July 2024),
printed pp.35--36, Table 8, adjacent prose, and sensitivity text.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 24
advice_n, advice_proxy = D(63), D(2523)
social_n, social_proxy = D(30), D(2856)
health_n, health_proxy = D(16), D(9846)
financial_gains = D(590936)
input_cost = D('367278.81')
published_value = D(1090987)

advice = advice_n * advice_proxy
social = social_n * social_proxy
health = health_n * health_proxy
scored_printed = advice + social + health
table8_total = scored_printed + financial_gains
swap_scored = advice + health_n * social_proxy + social_n * health_proxy
swap_total = swap_scored + financial_gains
headline_scored = published_value - financial_gains

assert (advice, social, health) == (D(158949), D(85680), D(157536))
assert table8_total == D(993101)
assert published_value-table8_total == D(97886)
assert swap_total == D(1090961)
assert published_value-swap_total == D(26)

print('Table 8 printed advice/social/health totals (GBP):', advice, social, health)
print('Table 8 printed scored-outcome sum (GBP):', scored_printed)
print('Table 8 plus financial gains (GBP):', table8_total)
print('Reported total and gap (GBP):', published_value, published_value-table8_total)
print('Table-literal ratio, conditional:', round(table8_total/input_cost, 6))
print('Reported-value ratio:', round(published_value/input_cost, 6))
print('Reported scored subtotal less financial gains (GBP):', headline_scored)
print('Swap counts 30/16, total and gap (GBP):', swap_total, published_value-swap_total)
print('Published financial-exclusion ratio:', round(headline_scored/input_cost, 6))
print('Table-literal financial-exclusion ratio:', round(scored_printed/input_cost, 6))
print('Prose amount sum (GBP):', D(158976)+D(295378)+D(45696))
print('Crossed prose amount checks (GBP):', social_n*health_proxy, health_n*social_proxy)

# NIHR Tables 8 and 9. Replace the original deadweight on each gross proxy once.
gross_proxies = (2773, 3209, 12623)
specified_counts = {"Printed counts": (63, 30, 16), "Swapped counts": (63, 16, 30)}
for label, counts in specified_counts.items():
    gross = sum(n * proxy for n, proxy in zip(counts, gross_proxies, strict=True))
    for deadweight in (0.50, 0.75):
        retained = gross * (1 - deadweight)
        print(f"{label}, {deadweight:.0%} scored deadweight: "
              f"with financial gains {(retained + 590936)/367278.81:.6f}; "
              f"without financial gains {retained/367278.81:.6f}")
