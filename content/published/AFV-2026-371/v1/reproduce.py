from math import floor
rows = ((168103,247211,68),(163285,230131,71),(114095,178279,66),(445483,655621,67))
for n,d,p in rows:
    print(f"{n:,}/{d:,}: calculated {100*n/d:.6f}%, reported {p}%")
for n,d,p in rows[2:]:
    lo = floor(100*n/(p+.5))+1
    hi = floor(100*n/(p-.5))
    print(f"Denominators permitting {p}% from {n:,}: {lo:,} to {hi:,}")
print(f"Pooled ratio at 172871 tranche 3 certificates: {445483/(247211+230131+172871):.6%}")
