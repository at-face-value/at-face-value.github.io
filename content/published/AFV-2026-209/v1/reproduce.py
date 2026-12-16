funding = 1001689
contracted, actual_clocks, actual_occasions = 8632, 17388, 30314
benchmark, clock, occasion = [funding / x for x in (contracted, actual_clocks, actual_occasions)]
print(f"Funded {benchmark:.6f}, actual clock {clock:.6f}, actual occasions {occasion:.6f}, provider cost per occasion {1734464/actual_occasions:.6f}")
print(f"Difference AUD 166 vs funded: +{100*(166/benchmark-1):.2f}%; 166 would require {funding/166:.2f} hours or funding AUD {166*contracted:,}")
print(f"Actual as % of correct benchmark: {100*clock/benchmark:.1f}%, {100*occasion/benchmark:.1f}%; vs 166: {100*clock/166:.1f}%, {100*occasion/166:.1f}%")
assert round(benchmark) == 116
