flows = [-1759,-2066,-3739,-7392,-7460,-6966,-6809,6352,6736,10325,14194,18251,22507,26969,31649,36555,41700,47095,52751,58682,64901,71421,78253,85400,92878,100701,108886]
def npv(rate,start=1):
    return sum(value/(1+rate)**year for year,value in enumerate(flows,start))
low,high = 0.,1.
for _ in range(100):
    middle = (low+high)/2
    if npv(middle)>0:
        low=middle
    else:
        high=middle
irr = (low+high)/2
assert round(npv(.12)) == 81661 and round(irr*100,2) == 27.23
print("Year, net benefit USD thousands, discounted at 12%")
for year,value in enumerate(flows,2015):
    print(f"{year}, {value}, {value/1.12**(year-2014):.6f}")
print(f"12% period one USDm {npv(.12)/1000:.6f}, time zero {npv(.12,0)/1000:.6f}, 9% period one {npv(.09)/1000:.6f}; IRR {irr:.6%}")
