# Published source rows, with cost per vessel in 2017 pounds.
business_npv = 0 - 27.42
print(f"Original ten-year business NPV: GBP {business_npv:.2f} million")
print(f"Annual business cost: GBP {1.9 + 1.0:.1f} million")
for small, freight, unit_cost in zip((300, 400, 500), (40, 50, 60), (8, 9, 10)):
    original = 540 + small + freight
    review_literal = 540 + 300 + freight
    print(f"Original counts and cost: {original}, GBP {original * unit_cost:,}")
    print(f"Literal review counts and cost: {review_literal}, GBP {review_literal * unit_cost:,}")
