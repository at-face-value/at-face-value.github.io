recurring, upfront=7.564,7.551
print(f"Recurring average dollars per OPO {recurring*1e6/54:.2f}")
for rate in (.03,.07):
    annuity=sum((1+rate)**-t for t in range(1,6))
    print(f"Annualized at {rate:.0%}: {recurring+upfront/annuity:.6f} million")
