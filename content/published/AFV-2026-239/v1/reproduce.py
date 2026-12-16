# South East Region Virtual Wards Evaluation v1.3, page 50.
# Each tuple is annualised net value and corresponding annualised virtual ward admissions.
rows = [(806360,1711),(-765962,730),(-91664,363),(-701710,1328),(2388320,818),
        (2488020,1908),(-369743,1781),(-128256,461),(-128266,199),(177919,1098),
        (196689,965),(7523316,3776),(-1713465,2397),(-256829,156),(-690112,217),
        (-350206,1865),(1921717,1266),(81382,233)]
positive = [(benefit, admissions) for benefit, admissions in rows if benefit > 0]
print(f"Positive financial rows: {len(positive)} of {len(rows)} ({len(positive)/len(rows):.2%}).")
total_admissions = sum(admissions for _, admissions in rows)
positive_admissions = sum(admissions for _, admissions in positive)
print(f"Admissions in positive rows: {positive_admissions:,} of {total_admissions:,} ({positive_admissions/total_admissions:.2%}).")
print(f"Net financial value across all rows: GBP {sum(benefit for benefit, _ in rows):,}.")
assert len(positive)==8 and total_admissions==21272
assert positive_admissions > total_admissions/2
