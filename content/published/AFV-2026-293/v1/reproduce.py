from decimal import Decimal as D

def d(s):return D(str(s))
def p(k,*a):print(k,*map(str,a),sep=' | ')

p('Mongolia modeled health payer and societal incremental costs',d('8.43')-d('17.81'),d('8.43')-d('17.81')-d('12.54'))
