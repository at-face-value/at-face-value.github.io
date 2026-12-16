from decimal import Decimal as D

# Davies et al. (2026), Table 2, purchasing and disposal costs in AUD and quantity.
rows = (
    ("Drapes",682303,7877000,971300),
    ("Gowns",317009,1289000,91200),
    ("Plastic containers",891914,5518000,46100),
    ("Quivers and light handles",76578,174000,10200),
    ("Metal instruments",46913,107000,35900),
    ("Towels",403821,303000,3200),
    ("Anaesthesia trays",122531,205000,7300),
    ("Anaesthetic mask airway",63227,93000,3900),
    ("Video laryngoscope",7166,21000,700),
    ("Metal laryngoscope blades",22342,97000,2100),
    ("Denture cups and lids",38550,4000,300),
    ("Anaesthetic circuits",11058,134000,8500),
)
n, purchase, disposal = (sum(row[i] for row in rows) for i in (1,2,3))
reported_purchase = 16_122_000
reported_disposal = 1_181_000
gap=reported_purchase-purchase
assert n==2_683_412
print(f"Devices: sum {n:,}")
print(f"Purchasing: sum AUD {purchase:,}; reported AUD {reported_purchase:,}; gap AUD {gap:,}")
print(f"Disposal: sum AUD {disposal:,}; reported AUD {reported_disposal:,}; gap AUD {reported_disposal-disposal:,}")
print(f"Maximum aggregate rounding difference (12 rows plus total): AUD {(len(rows)+1)*500:,}")
print(f"Gap as a fraction of printed purchasing total: {D(gap)/reported_purchase:.3%}")
print(f"Annual average purchasing totals, 5-year division: AUD {purchase/5:,.0f} vs AUD {reported_purchase/5:,.0f}")
print(f"Replacing only the video-laryngoscope row would require AUD {21000+gap:,}.")
print("Figure 3 reads roughly AUD 320,000 on that bar, but has no exact labels and other anaesthesia-category bars also differ.")
print("The subtotal is not a unique correction or an estimate of net savings.")
