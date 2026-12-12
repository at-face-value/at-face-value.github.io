"""Independent check of ministry Table 11 and Annex 7, from Poppler text of locked PDF."""
from decimal import Decimal as D, getcontext
from pathlib import Path
import re

getcontext().prec=30
source=Path(__file__).resolve().parents[3]/'03_Runs'/'Discovery'/'2026-12-13__education-infrastructure-twentysecond'/'bangladesh_source.txt'
text=source.read_text(encoding='utf-8')
pat=re.compile(r'^\s*(20(?:2[5-9]|[34][0-9]))\s+\$([\d,]+)\s+\$([\d,]+)\s+\$([\d,]+)\s+\$([\d,]+)',re.M)
matches=[(int(y),*[D(v.replace(',','')) for v in vals]) for y,*vals in pat.findall(text)]
assert len(matches)==50, len(matches)
a,b=matches[:25],matches[25:]
assert a==b, 'Table 11 and Annex 7 annual values disagree'
assert [x[0] for x in a]==list(range(2025,2050))
print('Table 11 and Annex 7 repeat',len(a),'matching year rows')
for y,c,bn,cp,bp in (a[0],a[1],a[-1]):
    t=y-2024
    print(y,'cost raw/PV',c,cp,'benefit raw/PV',bn,bp,'cost divide 6%',c/D('1.06')**t,'benefit multiply 6%',bn*D('1.06')**t)
print('raw totals',sum(x[1] for x in a),sum(x[2] for x in a))
print('printed PV-row totals',sum(x[3] for x in a),sum(x[4] for x in a))
def out(rate,offset=1):
    cp=sum(x[1]/(D(1)+rate)**(x[0]-2025+offset) for x in a)
    bp=sum(x[2]/(D(1)+rate)**(x[0]-2025+offset) for x in a)
    return cp,bp,bp-cp,bp/cp
for r in [D('0.05'),D('0.06'),D('0.12')]:
    print('discount',r,'t=1 cost,benefit,ENPV,BCR',*out(r))
print('6% t=0 alternative',*out(D('.06'),0))
def net(r):return out(r)[2]
lo,hi=D('0'),D('0.5')
for _ in range(100):
    mid=(lo+hi)/2
    if net(mid)>0:lo=mid
    else:hi=mid
print('IRR of Table 11 raw net flows',((lo+hi)/2)*100)

