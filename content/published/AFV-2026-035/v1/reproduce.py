from decimal import Decimal as D, getcontext
getcontext().prec = 30

# Moussa & Kim, FHI 360 (2026), PLANE CBA, Table 1 (printed p. 6),
# Table 2 (p. 8), and BCR definition/Table 3 (pp. 9-10).
counts = [153354, 139252, 157615, 157480]
cohort_per_pupil = [D('3872'), D('3128'), D('4589'), D('2723')]
cohort_benefit_m = [D('593.8'), D('435.6'), D('723.2'), D('428.8')]
reported_count = 607701
reported_mean = D('3301')
reported_benefit_m = D('2006.0')
program_cost = D('13693183')

assert sum(counts) == reported_count
for i, (n, b, m) in enumerate(zip(counts, cohort_per_pupil, cohort_benefit_m), 1):
    print(f'Cohort {i}: N={n:,}; N x displayed benefit=GBP {D(n)*b/D(1000000):,.6f}m; printed cohort benefit=GBP {m:,.1f}m')
row_sum = sum(cohort_benefit_m)
gap = row_sum - reported_benefit_m
weighted_mean = sum(D(n)*b for n, b in zip(counts, cohort_per_pupil))/D(reported_count)
assert row_sum == D('2181.4') and gap == D('175.4')
print(f'Cohort benefit sum=GBP {row_sum:,.1f}m; reported aggregate=GBP {reported_benefit_m:,.1f}m; gap=GBP {gap:,.1f}m')
print(f'Gap / reported aggregate={gap/reported_benefit_m*100:.4f}%')
print(f'Cohort-weighted per-pupil benefit=GBP {weighted_mean:,.2f}; reported aggregate mean=GBP {reported_mean:,}')
print(f'Reported N x reported mean=GBP {D(reported_count)*reported_mean/D(1000000):,.6f}m')
print(f'BCR from reported aggregate={reported_benefit_m*D(1000000)/program_cost:.6f}')
print(f'Conditional BCR from cohort row sum={row_sum*D(1000000)/program_cost:.6f}')
print('The conditional BCR does not establish a corrected model result.')
