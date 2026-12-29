"""Check the displayed whole-million-dollar net and independent UF calculation."""
benefits, costs, summary = 8873, 1639, 7639
body = benefits - costs
benefits_uf = 215_093_431
costs_uf = 39_729_817
clp_per_uf, clp_per_usd = 39_230, 951

print(f"Detailed net (US$ million): {body:,}")
print(f"Summary less detailed net: {summary-body:,}; {100*(summary-body)/body:.2f}% of detailed net")
print(f"Benefit-cost ratio: {benefits/costs:.5f}")
print(f"Net converted from summary sheet UF (US$ million): {(benefits_uf-costs_uf)*clp_per_uf/clp_per_usd/1e6:,.2f}")
print(f"Cost required at same gross benefit for summary net: {benefits-summary:,}")
print(f"Benefit required at same gross cost for summary net: {summary+costs:,}")
