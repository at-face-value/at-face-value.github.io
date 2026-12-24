from decimal import Decimal as D

for label, base, shock in (("Table A13.23",D("20410.37"),D("15379.08")),
                           ("Paragraph 50",D("20331.71"),D("15219.87"))):
    benefits = (base-shock)/D(".10")
    costs = benefits-base
    low = D(".60")*benefits-costs
    high = benefits-D("1.67")*costs
    assert (low>0 and high>0) == label.startswith("Table")
    print(f"{label}: benefits {benefits:.2f}; costs {costs:.2f}; 40% lower benefits NPV {low:+.2f}; 67% higher costs NPV {high:+.2f}")

# Appendix 13, Table A13.24, column 13. Year 2051 is absent.
years=[*range(2016,2051),2052,2053,2054]
net=[-2825,-7017,-8211,-5838,-3068,-2638,-3813,-12958,
     10122,10852,11066,11580,12124,12698,13304,13946,14623,15339,16096,
     16895,17740,18633,19577,20574,21628,22742,23919,25162,25185,25208,
     25233,25260,25288,25318,25350,25419,25457,32122]
assert len(years)==len(net)
visible=sum(D(value)/D("1.12")**(year-2015) for year,value in zip(years,net))
left=list(map(D,("2577.34","20287.33","422.63","159.46","563.06","2073.33","283.59")))
right=list(map(D,("2577.34","20287.33","438.76","173.13","630.27","2073.33","295.04")))
missing=sum((first*second).sqrt() for first,second in zip(left,right))-(D("1017.05")*D("1055.86")).sqrt()
interpolated=visible+missing/D("1.12")**36
assert round(visible,2)==D("19980.43") and abs(interpolated-D("20410.37"))<1
print(f"Visible NPV {visible:.2f}; with 2051 interpolated {interpolated:.2f} BDT million")
print(f"2025 total cost replacement subtracts {(D('636.87')-365)/D('1.12')**10:.2f} BDT million of NPV")
