from decimal import Decimal as D
options={"DEWATS":(1820,62),"CAS":(1213,118),"Johkasou":(9711,1189)}
for years in (10,15,16):
    factor=sum(D("1.045")**-t for t in range(1,years+1))
    results={}
    for name,(capital,operating) in options.items():
        benefit=638*factor
        cost=capital+operating*factor
        results[name]=benefit-cost
        print(f"{years} years, {name}: BCR {benefit/cost:.5f}, NPV {benefit-cost:.3f} USD thousand; OPEX-only {D(638)/operating:.5f}")
    print(f"CAS advantage: {results['CAS']-results['DEWATS']:.3f} USD thousand")
    assert (results["CAS"]>results["DEWATS"]) == (years<16)
