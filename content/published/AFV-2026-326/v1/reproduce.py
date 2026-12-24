from decimal import Decimal as D
standards = [5,10,25,50,100,250,500,1000]
for label, sequence, ratios, base100, base250 in (
    ("RCP2.6","-.2 18.6 29.6 33.2 34.3 32.6 30.6 28.0",".98 2.36 2.58 2.49 2.34 2.09 1.93 1.78","80.8","81.2"),
    ("RCP8.5","1.8 17.6 28.4 31.6 32.6 31.2 29.5 27.3","1.51 3.99 4.13 3.60 3.15 2.65 2.37 2.13","66.2","66.6"),
):
    npv = dict(zip(standards,map(D,sequence.split())))
    bcr = dict(zip(standards,map(D,ratios.split())))
    rank = sorted(npv,key=npv.get,reverse=True)
    assert rank[:2] == [100,50] and npv[100]-npv[50] > D(".1")
    assert max(bcr,key=bcr.get) == 25 and D(base250)>D(base100)
    print(f"{label}: 6% NPV optimum {rank[0]} years, runner-up {rank[1]}; loss at 250 years USD {npv[100]-npv[250]}bn")
