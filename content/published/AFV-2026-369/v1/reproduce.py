saved, ratio = 91, 21162
low, high = (saved-.5)/(ratio+.5), (saved+.5)/(ratio-.5)
print(f"Implied QALY loss {saved/ratio:.7f}; display bounds [{low:.7f}, {high:.7f}]")
assert low < .0043 < high and .00095 < low
for cutoff in (20_000,30_000):
    print(f"GBP {cutoff:,} postal net: prose {saved-cutoff*.0009:+.0f}, appendix {saved-cutoff*.0043:+.0f}")
print(f"GBP 30,000 nurse net: prose {-126-30_000*.0007:+.0f}, appendix {-126-30_000*.0066:+.0f}")
