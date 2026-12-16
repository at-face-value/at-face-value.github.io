from decimal import Decimal as D

# Derici et al., Table 3. Each percentage has its own reference cost.
for case, concurrent, staged in (
    ("Unilateral",D("2001.54"),D("3031.22")),
    ("Bilateral",D("2952.98"),D("3982.66")),
):
    difference = staged-concurrent
    print(f"{case}: absolute cost difference USD {difference:,.2f}")
    print(f"  Staged premium relative to concurrent: {difference/concurrent:.4%}")
    print(f"  Concurrent savings relative to staged: {difference/staged:.4%}")
