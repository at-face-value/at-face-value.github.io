from decimal import Decimal as D

def d(s):return D(str(s))
def p(k,*a):print(k,*map(str,a),sep=' | ')

for c,s,g,o in [(8.7,10.7,14.8,8.1),(3.5,6.7,9.6,9.3),(3.8,9.3,13.5,15.3),(3.0,3.2,4.4,1.7),(7.0,7.4,10.6,4.0)]:
 c,s,g,o=map(d,(c,s,g,o))
 p('Net fall prevention, one cost or two and displayed',s+g-c,s+g-2*c,o)

for setting,cost,medical,health in zip(('primary','social','home','informal','integral'),(8.7,3.5,3.8,3.0,7.0),(10.7,6.7,9.3,3.2,7.4),(14.8,9.6,13.5,4.4,10.6),strict=True):
    print(f'{setting}: gross ratio {(medical+health)/cost:.4f}; net divided by cost {(medical+health-cost)/cost:.4f}')
