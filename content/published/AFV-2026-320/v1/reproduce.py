from decimal import Decimal as D
pet = D("3.95")*390
tpa = D("3.1")*750
assert pet == D("1540.50") and tpa == 2325
assert D("1762.80")/390 == D("4.52")
assert D(2015)/D("3.1") == 650
gross = D("4341.99")
aggregate = gross-D("2984.40")
individual = aggregate+tpa-2015
pet_gap = D("1762.80")-pet
for title,value in (("Aggregate credits",aggregate),("Individual credits",individual),
                    ("Literal PET and aggregate",aggregate-pet_gap),
                    ("Literal PET and individual",individual-pet_gap)):
    print(f"{title}: USD {value:.2f} per tonne of PGA")
assert aggregate-pet_gap < D("1155.5") < D("1288.76") < individual-pet_gap
print(f"PET row gap USD {pet_gap:.2f}; TPA row gap USD {tpa-2015}; abstract vs Results gap USD {D('1363.85')-D('1240.12')}")
