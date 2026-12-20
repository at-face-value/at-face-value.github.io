from decimal import Decimal as D

def x(s):return D(str(s))
def out(label,*values):print(label,*map(str,values),sep=' | ')
def pv(k,r,n):
    return sum(k/(1+r)**t for t in range(1,n+1))

for r in (x('.08'),x('.12')):
    gross=pv(x(340000),r,7);cost=1240000+pv(x(228000),r,7)
    out('Kenya cold storage seven-year discounted gross, cost, balance, ratio at rate',r,gross,cost,gross-cost,gross/cost)
    out('Break-even residual at year seven if no other cashflows',r,(cost-gross)*(1+r)**7)
out('Undiscounted payback, gross and net operating contribution',x(1240000)/340000,x(1240000)/(340000-228000))
