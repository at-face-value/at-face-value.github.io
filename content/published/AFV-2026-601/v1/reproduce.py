total = 1078*98 + 62*1434
cases, stated, treatment = 11,17970,28745
print(f"Listed costs NIS {total:,}; per detected case NIS {total/cases:,.2f}")
print(f"Gap from stated total NIS {stated*cases-total:,}")
print(f"Illustrative treatment courses avoided per detected case to break even: {stated/treatment:.4f}")
