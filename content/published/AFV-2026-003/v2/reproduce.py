"""Reconstruct Azim et al., Tables 1–3 and Appendices 1–3, and test disclosed scope."""
from math import prod

# Table 2 and Appendix 1. Appendix 3 supplies participation inputs.
national_cases = (16083, 12989, 9640)
incidence = tuple(n * .6834 for n in national_cases)
wide_denominators = (79407679, 40741263, 41067467)
print("Rural cases:", [round(n, 4) for n in incidence])
print("Rates per 100,000:", [round(n / pop * 1e5, 6)
       for n, pop in zip(incidence, wide_denominators, strict=True)])
participation = (.9417, .9326, .8902)
late_stage = (.443, .277, .443)
per_case = (12066, 8911, 11938)
published = (55325007, 20435002, 31014898)
eligible_share = (.5303, .7186, .6726)
costs = (58331095, 1347670, 9338124)
cost = sum(costs)
approx_benefit = 0
for cancer, values in zip(("Oral", "Breast", "Cervical"),
                         zip(incidence, participation, late_stage, per_case, published, eligible_share),
                         strict=True):
    cases, uptake, late, saving, reported, share = values
    modelled = prod((cases, uptake, late, saving))
    approx_benefit += modelled
    print(f"{cancer}: detected={cases*uptake:.3f}; late={cases*uptake*late:.3f}; "
          f"rounded-input benefits={modelled:,.2f}; reported={reported:,}; "
          f"share-scaled={reported*share:,.2f}")
assert abs(approx_benefit / sum(published) - 1) < .001
scaled = sum(b*s for b,s in zip(published, eligible_share, strict=True))
print(f"Base: benefits={sum(published):,}, costs={cost:,}, BCR={sum(published)/cost:.9f}")
print(f"Fixed-cost scenario: benefits={scaled:,.2f}, BCR={scaled/cost:.9f}")
print(f"Rebuilt benefit at printed input precision: {approx_benefit:,.2f}")
print(f"Shortfall to break even: {cost-scaled:,.2f}; {(cost-scaled)/cost:.4%} of total costs")
print(f"Referral-only break-even reduction: {(cost-scaled)/costs[-1]:.4%}")
print(f"If referral-test cost alone vanished: BCR={scaled/sum(costs[:2]):.6f}")
print(f"Table 2 breast if 72% used: {8877*.933*.72:.1f} advanced cases")
tests = 4596 * 15 * 12
print(f"Table 1 / S12 referral reconstruction: {tests:,} annual tests, "
      f"BDT {tests*1200:,}, USD {tests*1200/106.31:,.2f}")

# Late-stage sensitivity, Azim et al., Appendix 2.
shifts = sum(n * s for n, s in zip((10350, 8278, 5865), late_stage, strict=True))
for factor, ratio, expected in ((0.8, 1.01, 6065), (1.2, 2.27, 13646)):
    assert round(shifts * factor**2) == expected
    print(f'Sensitivity: single={shifts * factor:.0f}; observed={expected}; relative BCR change={ratio / 1.55 - 1:.2%}')
    scenario_benefits = sum(published) * factor**2
    print(f'BCR full cost={scenario_benefits / cost:.5f}; excluding upazila={scenario_benefits / (cost - costs[1]):.5f}')
