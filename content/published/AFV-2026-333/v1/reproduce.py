from decimal import Decimal as D
vt,ft=D(1753)/510,D(990)/368
lo,hi=D("1752.5")/D("510.5"),D("1753.5")/D("509.5")
assert round(vt,2)==D("3.44") and round(ft,2)==D("2.69")
assert lo>D("2.69")
print(f"VT {vt:.6f}; FT {ft:.6f}; VT rounding interval {lo:.6f} to {hi:.6f}")
print(f"Cost implied by 2.69: USD {D(1753)/D('2.69'):.2f}; relative advantage {(vt/ft-1)*100:.2f}%")
