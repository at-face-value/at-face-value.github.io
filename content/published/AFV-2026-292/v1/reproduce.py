from decimal import Decimal as D

def d(x):return D(str(x))
def out(k,*a):print(k,*a,sep=' | ')

out("Migraine cohort base net, cohort total, indirect share and annualization",
    d("93.3")+d("8.4")+d("316.2")+d("1182.9")-1361-80,
    d("159.8")*148,d("1499.1")/d("1600.8"),d("159.8")*4)
out("Migraine 6-month published prose and subset aggregation",
    3*(d("26.7")+d("24.9")),d("314.7")-d("159.9"),83*d("314.7"))
out("Migraine supplement exact quarterly sums and synthetic mix of denominators",
    d("74.7")+d("55.2")+25,d("154.9")*83,d("154.9")+d("159.8"))
