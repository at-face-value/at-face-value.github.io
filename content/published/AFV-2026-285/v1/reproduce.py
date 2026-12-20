from decimal import Decimal as D

def d(x):return D(str(x))
def out(k,*a):print(k,*a,sep=' | ')

# Kerala shrimp replacement options, scanned source Table 5.
for name,benefit,cost in [("33%",13192199389,3073248100),("67%",12639948114,2852252381)]:
    out("Kerala "+name,benefit-cost,d(benefit)/cost)
out("Kerala literal printed comparative values",10118951289-97877695734)
