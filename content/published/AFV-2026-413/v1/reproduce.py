from statistics import mean
preferred,deferred = (93.6,109.6,128.4),(72.2,78,83.5)
assert round(mean(preferred),1)==110.5
assert all(a>b for a,b in zip(preferred,deferred))
print(f"Stated capital estimate difference AUD {34.4-14.5:.1f}m")
print(f"Weighted preferred and deferred AUD {mean(preferred):.6f}m and {mean(deferred):.6f}m")
