annual = 300+79.80
total = 3*annual
years = sum([26,52,52])
assert round(total/44,2) == 25.90
assert round(total/years,2) == 8.76
print(f"Three-year cost GBP {total:.2f}; pupil-years {years}; printed calculation GBP {total/44:.6f}")
print(f"Aligned GBP {total/years:.6f}; using the rounded mean count GBP {annual/44:.6f}")
