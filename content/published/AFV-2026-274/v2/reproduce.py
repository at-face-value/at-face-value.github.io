from decimal import Decimal as D

def d(s):return D(str(s))
def p(k,*a):print(k,*map(str,a),sep=' | ')

costs=[d('72.47'),d('141.53'),d('368.16')]
effects=[d('.75137'),d('.75142'),d('.75146')]
for k in (0,1):
 p('UTI sequential slope',k,(costs[k+1]-costs[k])/(effects[k+1]-effects[k]))
p('UTI convex interpolation at family care cost',effects[0]+(costs[1]-costs[0])/(costs[2]-costs[0])*(effects[2]-effects[0]))
