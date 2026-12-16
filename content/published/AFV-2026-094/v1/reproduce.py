"""Check disclosed Fabry cost units against named market listings."""
from decimal import Decimal as D

table_price, table_strength = D(4880), D(50)  # Huang et al., Table 1.
hubei_price, hubei_strength = D(4880), D(50)  # Different product, row 481.
nhsa_strength = D("3.5")  # All registered strengths in cited 2023 application.
hunan_alfa_price = D(3100)  # Separate Hunan posting for named product.
print(f"Article price basis: CNY {table_price/table_strength:.2f} per listed mg")
print(f"Different product's Hubei price and listed strength match both fields: "
      f"{(table_price,table_strength)==(hubei_price,hubei_strength)}")
print(f"Named product's documented registered vial: {nhsa_strength} mg")
illustrative_ratio = (hunan_alfa_price/nhsa_strength)/(table_price/table_strength)
print(f"Illustrative comparison of posted prices on common unit: {illustrative_ratio:.6f}x")
assert table_strength != nhsa_strength
