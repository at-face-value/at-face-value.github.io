# https://www.wsipp.wa.gov/BenefitCost/Program/{id} 18 December 2026
# ID, four benefit accounts (taxpayers first), benefits, signed cost, net, ratio, percent
from fractions import Fraction as Q
rows = [
    ('195', [2103, 156, 4512, -3894], 2878, -9860, -6982, '29/100', 29),
    ('591', [344, 798, 8, -10040], -8890, -20236, -29127, '-11/25', 0),
    ('240', [5931, 13172, 398, -307], 19196, -1021, 18174, '1879/100', 90),
    ('1005', [312, 736, 388, -4], 1432, -9, 1423, '335/2', 54),
    ('966', [-4414, -1488, -9643, -2021], -17567, -364, -17931, '-4823/100', 2),
    ('1041', [2520, 0, 4415, 1115], 8049, -290, 7759, '694/25', 83),
    ('202', [1365, 366, 1865, 2097], 5693, -472, 5222, '1207/100', 57),
    ('773', [938, 2400, 1826, -626], 4539, -719, 3820, '158/25', 67),
    ('1047', [7458, 0, 14089, 3247], 24795, -963, 23832, '103/4', 100),
    ('70', [3026, 4965, 4518, -1929], 10580, -4601, 5978, '23/10', 56),
    ('574', [4870, 11471, 6047, -287], 22100, -574, 21527, '3853/100', 67),
    ('241', [21932, 40773, 5422, 2344], 70472, -691, 69780, '10197/100', 100),
]
h,m=Q(1,2),Q(1,200)
residuals=[]; ratios=[]
print('ID, possible benefit, possible positive cost, common account adjustment, fiscal midpoint, percent')
for i,A,B,C,N,r,p in rows:
    R=Q(r)
    if B+C!=N: print('Net residual',i,B+C-N)
    if sum(A)!=B: residuals.append(i)
    if round(Q(B,-C),2)!=R: ratios.append(i)
    lo,hi=-C-h,-C+h
    L=[(0,B-h),(0,sum(A)-2),(1,N-h),(R-m,0)]
    U=[(0,B+h),(0,sum(A)+2),(1,N+h),(R+m,0)]
    for u,x in L:
        for w,y in U:
            if u>w: hi=min(hi,Q(y-x,u-w))
            elif u<w: lo=max(lo,Q(y-x,u-w))
            else: assert y>x
    assert 0<lo<hi
    D=(lo+hi)/2
    T=(max(u*D+x for u,x in L)+min(w*D+y for w,y in U))/2
    adj=(T-sum(A))/4
    assert abs(adj)<h and sum(a+adj for a in A)==T and abs(T-B)<h
    assert abs(D+C)<h and abs(T-D-N)<h and abs(T/D-R)<m
    assert abs(B+C)>1 and (B+C>0)==(N>0)
    print(i,T,D,adj,A[0]+C,p)
print('Account mismatches',residuals)
print('Ratio mismatches',ratios)
print('Positive net, taxpayer midpoint positive, percent >=75:',
      sum(x[4]>0 for x in rows),sum(x[1][0]+x[3]>0 for x in rows),sum(x[-1]>=75 for x in rows))
