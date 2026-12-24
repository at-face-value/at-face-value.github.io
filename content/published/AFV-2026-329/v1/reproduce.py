anchors = [(1,0),(10,.05),(20,.10),(30,.15),(40,.20),(50,.25)]
def efficiency(k):
    for (start, low), (end, high) in zip(anchors, anchors[1:]):
        if start <= k <= end:
            return low+(k-start)*(high-low)/(end-start)
    raise ValueError(k)

def cash(k, shock):
    e = efficiency(k)
    return k*(-1.312+70.088*e-shock*1.5552*(1+e))

def threshold(function):
    if function(1) >= 0:
        return 1
    for k in range(1,50):
        low, high = function(k), function(k+1)
        if low <= 0 < high:
            return k-low/(high-low)
    raise ValueError("Threshold beyond scale 50")

annuity = sum(1.1**-t for t in range(1,11))
for shock, financial in ((-1,30.38),(0,34.21),(1,38.31)):
    operating = threshold(lambda k: cash(k,shock))
    invest = threshold(lambda k: annuity*cash(k,shock)-225.89*k**.65)
    assert round(invest,2) == financial
    if shock == 0:
        continuous = 1 + 1.312/70.088*9/.05
        assert round(continuous,2) == 4.37
        print(f"Reference continuous operating threshold: {continuous:.4f}")
    print(f"FCR sign {shock:+d}: scale-one CF {cash(1,shock):.4f}; integer-grid operating {operating:.4f}; financial {invest:.4f}")
assert threshold(lambda k: cash(k,-1)) == 1
assert round(threshold(lambda k: cash(k,1)),2) == 8.50

