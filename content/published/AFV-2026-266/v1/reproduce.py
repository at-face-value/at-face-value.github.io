from decimal import Decimal as D

def d(x):return D(str(x))
def out(k,*a):print(k,*a,sep=' | ')

# Philippines PAD P171419 main and Annex 3.
base_cost=d(139)/(d("4.7")-1)
base_benefit=base_cost*d("4.7")
out("Philippines standalone marginal cases and combined stress",
    123+110-139,108+80-139,base_cost,base_benefit,d("1.2")/(d("2.5")-1))
out("Philippines same-scope BCR identities",
    d("4.7")/d("1.2"),d("4.7")*d(".8")/d("1.2"))
