from decimal import Decimal as D

# Kuwornu et al., Table 1 distinct probability and bracketed SD pairs.
pairs = [
    (".97",".18"), (".94",".18"), (".06",".84"), (".03",".25"),
    (".88",".18"), (".08","1.83"), (".01",".94"), (".02","1.15")
]
half_unit = D(".005")
robust_violations = 0
for m, s in pairs:
    mean, sd = D(m), D(s)
    max_mean = mean+half_unit if mean < D(".5") else mean-half_unit
    max_sd = (max_mean*(1-max_mean)).sqrt()
    minimum_printed_sd = sd-half_unit
    if minimum_printed_sd > max_sd:
        robust_violations += 1
    scaled = sd/100
    print(f"Mean {mean:.2f}; printed SD {sd:.2f}; maximum SD with rounding {max_sd:.5f}; "
          f"robust violation {minimum_printed_sd > max_sd}; percent-point scale {scaled:.4f}; "
          f"admissible after rescaling {scaled**2 < mean*(1-mean)}")
print(f"Distinct robust violations: {robust_violations}")
