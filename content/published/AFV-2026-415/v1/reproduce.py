print(f"Appraisal economic less completion {24.8-22.3:.1f} pts; reported comparison {23.7-22.3:.1f} pts")
print(f"IEG completion display gap {22.4-22.3:.1f} pts")
first,second = (4*value/(15.71+22.39) for value in (15.71,22.39))
assert round(first,2)==1.65 and round(second,2)==2.35
print(f"Split rating values {first:.6f} and {second:.6f}; sum {first+second:.6f}; using printed intermediate 2.65 gives {1.65+2.65:.2f}")
