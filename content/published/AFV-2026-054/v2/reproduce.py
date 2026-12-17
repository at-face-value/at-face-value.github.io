"""Kowada 2026 BMJ Open Table 1 displayed-point frontier and ICER bounds.

Units: 2026 article's US dollars per screened person and discounted QALYs.
Standard-library Decimal only; values transcribed from Table 1.
"""
from decimal import Decimal as D
from itertools import product

raw = [
    ('No screening', '146.9', '24.9820'),
    ('Current pre-entry CXR', '124.0', '25.0742'),
    ('Postentry CXR', '142.4', '25.0742'),
    ('AI-assisted CXR', '146.0', '25.0963'),
    ('IGRA 9H', '156.7', '25.0965'),
    ('IGRA 3RH', '148.2', '25.0994'),
    ('IGRA 3HP SAT', '153.7', '25.0998'),
    ('IGRA 6H', '147.6', '25.1009'),
    ('IGRA 4R', '148.2', '25.1024'),
    ('IGRA 1HP DOT', '283.7', '25.1040'),
    ('IGRA 3HP DOT', '200.1', '25.1042'),
]
pts = [(n, D(c), D(q)) for n,c,q in raw]
def slope(a,b): return (b[1]-a[1])/(b[2]-a[2])

non_strong = []
for p in sorted(pts, key=lambda z:(z[2],z[1])):
    if any(q != p and q[1] <= p[1] and q[2] >= p[2] for q in pts):
        continue
    non_strong.append(p)

frontier = []
for p in non_strong:
    while len(frontier)>1 and slope(frontier[-2],frontier[-1]) >= slope(frontier[-1],p):
        frontier.pop()
    frontier.append(p)

find = lambda s: next(p for p in pts if p[0] == s)
cxr, h6, r4, dot = [find(s) for s in
    ('Current pre-entry CXR','IGRA 6H','IGRA 4R','IGRA 3HP DOT')]
line_at_6h = cxr[1]+(r4[1]-cxr[1])*(h6[2]-cxr[2])/(r4[2]-cxr[2])
low = (D('148.15')-D('124.05'))/(D('25.10245')-D('25.07415'))
high = (D('148.25')-D('123.95'))/(D('25.10235')-D('25.07425'))

print('Non-strongly-dominated:', [p[0] for p in non_strong])
print('Displayed lower convex frontier:', [p[0] for p in frontier])
print('CXR to 4R ICER, $/QALY:', slope(cxr,r4))
print('6H minus CXR-to-4R line, $:', h6[1]-line_at_6h)
gap_extremes=[]
for signs in product((-1,1), repeat=6):
    base=(D('124.0'),D('25.0742'),D('147.6'),D('25.1009'),D('148.2'),D('25.1024'))
    half=(D('.05'),D('.00005'),D('.05'),D('.00005'),D('.05'),D('.00005'))
    c0,q0,c6,q6,c4,q4=(x+s*h for x,s,h in zip(base,signs,half))
    gap_extremes.append(c6-(c0+(c4-c0)*(q6-q0)/(q4-q0)))
print('6H above CXR-to-4R line under display rounding, $:',min(gap_extremes),max(gap_extremes))
print('4R to 3HP DOT ICER, $/QALY:', slope(r4,dot))
print('CXR to 4R interval under display rounding, $/QALY:', low, high)
print('Results prose CXR to 4R ICER, $/QALY:', 537)
print('3HP DOT preferred at $50,000/QALY: ', slope(r4,dot) < D(50000))
assert [p[0] for p in frontier] == ['Current pre-entry CXR','IGRA 4R','IGRA 3HP DOT']
assert h6[1]-line_at_6h > D('0.5')
assert min(gap_extremes) > 0
assert low > D(537)
