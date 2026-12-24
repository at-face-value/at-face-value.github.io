factor = sum(1.07**-t for t in range(1,51))
for name, benefit, cost, annual, capex, maintenance in (
    ("Old River Cove FEMA", 90.202, 10.470, 6.536, 9.200, .092),
    ("Old River Cove Texas", 190.892, 10.470, 13.832, 9.200, .092),
    ("Coastal Heritage FEMA", 8.653, 14.148, .627, 12.437, .124),
    ("Coastal Heritage Texas", 21.722, 14.148, 1.574, 12.437, .124),
):
    model_b = annual*factor
    model_c = capex+maintenance*factor
    assert (model_b > model_c) == (benefit > cost)
    print(f"{name}: BCR {benefit/cost:.6f}; NPV USDm {benefit-cost:.3f}; "
          f"annual reconstruction USDm {model_b:.4f} and {model_c:.4f}")
print(f"Annuity factor {factor:.9f}")
