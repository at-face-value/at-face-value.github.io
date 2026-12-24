from decimal import Decimal as D
values=list(map(D,("109.09","81.82","136.36")))
weighted=sum(values)/3
assert weighted==D("109.09") and max(values)<259
delta=weighted-D("109.07")
difference=D("5.40")-D("6.21")
earlier=D("287.62")-D("234.83")
assert difference<0 and earlier>D(52)
print(f"Option 2 weighted gross AUD {weighted}m; advantage AUD {delta}m or {delta/D('109.07')*100:.4f}%")
print(f"Option 2 cost less Option 1: AUD {difference}m; Option 3 net lead AUD {D('110.99')-D('103.69')}m")
print(f"Earlier project gross gap AUD {earlier}m or {earlier/D('234.83')*100:.4f}%")
