"""Reconstruct Annex 4 Component 2 attenuation BCRs."""
from decimal import Decimal as D

cost = D("51.46")
beneficiaries_m = D("1.4")
income_pv = D(12794) * (1-D("1.10")**-40) / D(".10")
for attenuation, aggregate_bn, per_person, published in (
    (".2", "2.0", "1438", 311), (".34", "3.4", "2445", 528), (".5", "5.1", "3597", 98),
):
    displayed = D(aggregate_bn)*1000/cost
    detailed = D(per_person)*beneficiaries_m/cost
    model = income_pv * D(".23") * D(".25") * D(attenuation) * beneficiaries_m / cost
    implied_cost = D(aggregate_bn)*1000/published
    assert abs(detailed-model) < D(".05") and model > 1
    print(f"Attenuation {attenuation}: BCR {displayed:.5f}, {detailed:.5f}, model {model:.5f}; printed {published}; implied cost {implied_cost:.5f} USD m")
assert D("2000")/31 > D("54.9")
print(f"Implied cost at paragraph 10 low BCR of 31: {D('2000')/31:.5f} USD m")

