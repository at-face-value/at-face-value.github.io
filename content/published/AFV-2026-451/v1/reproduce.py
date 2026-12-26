flows = (-21.8, -141.5, -100.6, -45.1, 32.1, 36.7, 38.8, 41.5, 44.8, 47.6, 49.7,
         50.8, 54.3, 58.3, 62.7, 65.9, 68.9, 73.6, 76.9, 83.2, 87.1, 92.4)
def npv(rate):
    return sum(cash / (1 + rate)**period for period, cash in enumerate(flows, start=1))
lo, hi = 0, 1
for _ in range(80):
    mid = (lo + hi) / 2
    if npv(mid) > 0:
        lo = mid
    else:
        hi = mid
print(f'IRR {(lo + hi) / 2:.6%}')
print(f'NPV at 12 percent USD {npv(.12):,.5f} million')
