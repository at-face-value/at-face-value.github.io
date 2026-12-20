from decimal import Decimal as D

def d(x):return D(str(x))
def out(k,*a):print(k,*a,sep=' | ')

# Bangladesh cage culture, Table 3.
for treatment,income,spend in [("T1","40454.56","36246"),("T2","28794.10","29228"),("T3","45415.88","34466.67")]:
    out("Cage model "+treatment,d(income)/d(spend))
out("Cage model upper ratio from three replicates with generous population SD rounding",d("1.205")+D(2).sqrt()*d(".065"))
