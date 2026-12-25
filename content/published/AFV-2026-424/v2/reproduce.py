from decimal import Decimal as D

base, rate = D("73.7"), D("1.12")
for start in (2020, 2021):
    for first in (D("44.7"),D("44.8")):
        deductions = [(2024,first),(2025,D("34")),(2025,D("13.6"))]
        pv = sum(value/rate**(year-start+1) for year,value in deductions)
        delay = sum(value for _,value in deductions)-pv
        if start == 2020:
            assert round(base-pv,1)==D("24.2")
        print(f"Start {start}, first cancellation {first}: PV {pv:.6f}, adjusted NPV {base-pv:.6f}, principal delay {delay:.6f} USDm")
print(f"One-year origin diagnostic: {base/rate:.6f} or {base*rate:.6f} USDm; break-even deduction {base} USDm")
