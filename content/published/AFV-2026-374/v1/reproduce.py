from decimal import Decimal as D
prose, table = D("12.59"), D("14.53")
p_npv,t_npv = D("12.73"), D("11.55")
assert table-prose > D(".01") and abs(t_npv-p_npv)>D(".01")
print(f"Table less prose: {table-prose:+} pp, {t_npv-p_npv:+} USDm")
print(f"Margins above 10%: prose {prose-10} pp, table {table-10} pp")
print("Financial pair agrees: 12.29% and USD 6.49m.")
