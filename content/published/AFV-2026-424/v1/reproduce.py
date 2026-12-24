from datetime import date
approval=date(2020,2,18)
effectiveness=date(2021,3,16)
print(f"Approval {approval}; effectiveness {effectiveness}; elapsed {(effectiveness-approval).days} days")
print(f"Fixed-flow date shift by plus/minus one year: {73.7*1.12:.3f}, {73.7/1.12:.3f} million (illustrative)")
