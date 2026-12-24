def pv(flows, rate, first=0):
    return sum(value/(1+rate)**t for t,value in enumerate(flows,first))

def irr(flows):
    low,high=0,.2
    for _ in range(65):
        mid=(low+high)/2
        if pv(flows,mid)>0:
            low=mid
        else:
            high=mid
    return (low+high)/2

cases = [
    (32106.33,226550.98,[(0,616653,-31385.92,-171219,.4),(35,405024,-9596.08,53222,5.5),(45,344559,-3370.41,117347,7.8),(55,284093.64,2855.26,181473,10.8)]),
    (50217.50,367038.68,[(0,1000008,-52746.25,-298409,.2),(35,657005,-17429.68,65360,5.1),(45,559004,-7339.23,169294,7.3),(55,461003.21,2751.22,273228,10.3)]),
]
for variant,(margin,terminal,rows) in enumerate(cases,1):
    corrected={}
    for tier,investment,operating,reported,reported_irr in rows:
        bare=[operating-investment]+[margin]*14
        flows=bare[:-1]+[bare[-1]+terminal]
        at4=pv(flows,.04,1)
        at7=corrected[tier]=pv(flows,.07)
        assert round(at4)==reported
        assert round(100*irr(flows),1)==reported_irr
        print(f"V{variant} {tier}%: 4% EUR {at4:.2f}; 7% at years 0/1 EUR {at7:.2f}/{pv(flows,.07,1):.2f}; IRR {100*irr(flows):.3f}%; 7% without residual EUR {pv(bare,.07):.2f}")
    assert corrected[35]<0<corrected[45]
    print(f"Interpolated 7% subsidy threshold: {35-10*corrected[35]/(corrected[45]-corrected[35]):.2f}%")

