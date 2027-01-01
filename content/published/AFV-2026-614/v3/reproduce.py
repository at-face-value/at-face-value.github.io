from decimal import Decimal as D
intervention, exams, fillings = map(D,["60.30","7.70","7.00"])
print(f"Conditional same-scope undiscounted incremental cost EUR {intervention-exams-fillings}")
print(f"Table 2 discounted incremental cost EUR {D('1060.10')-D('1081.20')}")
