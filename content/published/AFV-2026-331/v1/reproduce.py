from decimal import Decimal as D
shown=D(".0683")
derived=(D(3)+D(".88")*D("2.95"))/100
assert derived==D(".05596")
assert (D("3.5")+D(".885")*D("2.955"))/100<shown
for year,reported in zip((1,3,15,16,23,30),map(D,("1.068","1.219","2.694","2.878","4.570","7.258"))):
    high,low=(1+shown)**year,(1+derived)**year
    assert round(high,3)==reported
    print(f"Year {year}: printed {reported}, at 6.83% {high:.3f}, at 5.596% {low:.3f}")
for rate in (shown,derived):
    print(f"Final-year PV at {100*rate:.3f}%: EUR {D(12481000)/(1+rate)**30:,.2f}")
