base = 30697166
print(f"Support per centre USD {base/753:,.2f}; USD thousand {base/753000:.1f}")
print(f"Support per beneficiary USD {base/185968:.2f}")
print(f"Admin per beneficiary USD {1653591/185968:.2f}")
assert round(base/753000, 1) == 40.8
