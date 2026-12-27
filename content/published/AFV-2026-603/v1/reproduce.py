home, inpatient = 1445.51,4574.21
home_total, inpatient_total = 31617.71,80975.54
print(f"Home share {home/inpatient:.2%}; lower by {1-home/inpatient:.2%} per Barthel point")
print(f"Mean total cost reduction {1-home_total/inpatient_total:.2%}")
print(f"Inpatient IADL cost SD at NTD 30 per USD: USD {37140.36/30:,.2f}")
