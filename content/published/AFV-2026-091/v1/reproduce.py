from decimal import Decimal as D

# Kwon, Squires and Young (2025), Table 1 means relative to usual care.
rows = {
    'UC': (0, D('0')),
    'R': (5_609_678, D('2371.6')),
    'SR': (54_293_886, D('9915.1')),
    'R+SR': (60_993_792, D('12413.0')),
    'P': (246_878_182, D('10386.3')),
    'R+P': (249_448_665, D('12230.0')),
    'P+SR': (280_980_595, D('17319.5')),
    'RC': (284_401_514, D('18934.3')),
}

def crossing(earlier,later):
    cp,qp = rows[earlier]
    cn,qn = rows[later]
    return (cn-cp)/(qn-qp)

def nmb(threshold,name):
    cost,qaly = rows[name]
    return threshold*qaly-cost

for p,q in zip(('UC','R','R+SR'),('R','R+SR','RC')):
    print(f"{p} to {q}: GBP {crossing(p,q):,.5f} per QALY")
for threshold in (0,2000,3500,5500,6000,20_000,28_000,30_000,34_000,34_500,40_000):
    rank = sorted(rows,key=lambda name:nmb(threshold,name),reverse=True)
    print(f"GBP {threshold:>6,}/QALY: {rank[0]:4} highest expected NMB "
          f"GBP {nmb(threshold,rank[0]):>14,.1f}; RC minus R+SR GBP {nmb(threshold,'RC')-nmb(threshold,'R+SR'):+,.1f}")

delta_cost=rows['RC'][0]-rows['R+SR'][0]
delta_qaly=rows['RC'][1]-rows['R+SR'][1]
print(f"Rounding bound on RC vs R+SR crossover: GBP {(delta_cost-1)/(delta_qaly+D('.1')):.2f} "
      f"to {(delta_cost+1)/(delta_qaly-D('.1')):.2f}")
print(f"For crossover exactly at GBP 28,000, cost difference at same effects would be GBP {28000*delta_qaly:,.0f}, "
      f"or QALY gain at same costs {D(delta_cost)/28000:,.2f}")
