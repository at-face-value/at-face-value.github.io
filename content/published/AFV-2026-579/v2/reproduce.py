from math import erfc,sqrt,comb
h,i,nh,ni = 28,34,441,422
pooled=(h+i)/(nh+ni)
z=(h/nh-i/ni)/sqrt(pooled*(1-pooled)*(1/nh+1/ni))
print(f'Unpaired margin difference {(h/nh-i/ni)*100:.4f} percentage points; Pearson p {erfc(abs(z)/sqrt(2)):.5f}')
def weight(k):
    return comb(nh,k)*comb(ni,h+i-k)
observed=weight(h)
print(f'Fisher two-sided {sum(weight(k) for k in range(h+i+1) if weight(k)<=observed)/comb(nh+ni,h+i):.5f}')
