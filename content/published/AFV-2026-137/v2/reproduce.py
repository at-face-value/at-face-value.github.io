"""Audit the published hospitalization input algebra in Gandjour et al.

doi:10.1038/s41746-025-02209-6, Eqs 2–5 and Table 2.
Chinn (2000), Statistics in Medicine 19:3127–3131, section 2.
Economic aggregate calculation only. Python 3 standard library.
"""
from math import exp, isclose, log

amount, factor, starting_or = 0.2, 1.81, 0.53
def adjusted_ratio(source_or):
    standardized_outcome = abs(log(source_or)) / factor
    return source_or ** (amount / standardized_outcome)

collapsed = exp(-amount * factor)
print(f"Published rounded calculation: {starting_or**.57:.9f}")
print(f"Unrounded formula with OR {starting_or}: {adjusted_ratio(starting_or):.9f}")
print(f"Closed form: {collapsed:.9f}")
for source in (0.30, 0.80):
    reconstructed = adjusted_ratio(source)
    print(f"Same derivation with illustrative starting OR {source:.2f}: {reconstructed:.9f}")
    assert isclose(reconstructed, collapsed)

hospitalizations_avoided, unit_cost = 0.13, 17226
print(f"Gross reported hospitalization offset: USD {hospitalizations_avoided*unit_cost:,.2f} per patient-year")
