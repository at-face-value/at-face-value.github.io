for r,pv,reported in ((.03,487_964_345,54_323_376),(.07,400_459_726,57_016_456)):
    factor = sum((1+r)**-t for t in range(1,11))
    annual = pv/factor
    print(f"{r:.0%}: end-year USD {annual:,.2f}; start-year {annual/(1+r):,.2f}; "
          f"end-year delta {annual-reported:+,.2f}; PV supporting reported annual {reported*factor:,.2f}")
    if r == .07:
        assert round(annual) == reported
    else:
        assert abs(annual-reported) > .6
