net = (-8.14,-20.60,-87.17,-105.11,-16.26,51.15,97.20,154.24,153.77,152.43,152.79,154.71,158.96,162.07,164.04,166.91,169.80,176.35,178.06,181.72,181.46,176.07,117.67,51.06,19.19,9.48)
lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo+hi)/2
    if sum(value/(1+mid)**year for year,value in enumerate(net))>0:
        lo=mid
    else:
        hi=mid
print(f'Portfolio rate from Table A15.2: {(lo+hi)/2:.6%}')
