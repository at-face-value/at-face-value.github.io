"""Australian Home Medicines Review count and stated national coverage."""
claims = 478_691
benchmark = 17_800_000
percentages = (14., 19.9, 23.4, 27.8, 28.2)
print(f"Annual chart values: {percentages}, simple mean {sum(percentages)/len(percentages):.2f}%")
print(f"13% of annual benchmark: {.13*benchmark:,.0f}; 28.2%: {.282*benchmark:,.0f}")
print(f"All period claims divided by one-year benchmark: {claims/benchmark:.6%}")
print(f"Benchmark per 100 for elapsed years: {100*(claims/4.5)/benchmark:.6f}")
print(f"Benchmark per 100 for five chart year bins: {100*(claims/5)/benchmark:.6f}")
print(f"All period claims at 13% would imply denominator {claims/.13:,.0f}")
print(f"Distinct suspected ADE ratio using Table 4.3 totals: {62758/claims:.6%}")
print(f"FY24-25 28.2% of 18.3 million national PBS patients: {.282*18_300_000:,.0f}")
