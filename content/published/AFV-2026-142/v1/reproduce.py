"""Denham et al. investment reconciliation with underlying SROI report Table 14."""
annual = 163_538 + 79_278_096
for first in (0, 1):
    pv = sum(annual / 1.05**year for year in range(first, first+3))
    print(f"First payment t={first}: PV AUD {pv:,.2f}")
print(f"Undiscounted annual stream total: AUD {3*annual:,}")
benefit = 406.77
for investment in (227.16, 277.16):
    print(f"Investment AUD {investment:.2f}m: SROI {benefit/investment:.8f}; net value AUD {benefit-investment:.2f}m")
