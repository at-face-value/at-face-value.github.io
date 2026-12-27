net = (-4244600,-59655715,-49613563,-39560362,-74797620,49605887,49610033,49614180,49618327,49622473,49630767,49634913,49639060,49643207,49651500,49655647,49663940,49668087,49672234,49676380)

def present_value(rate):
    return sum(value/(1+rate)**year for year,value in enumerate(net,start=1))

low,high = 0.0,1.0
for _ in range(60):
    candidate=(low+high)/2
    if present_value(candidate)>0:
        low=candidate
    else:
        high=candidate
shown = -14346667+111847+118272+203188
print(f'NPV at 10 percent USD {present_value(.1):,.2f}; IRR {(low+high)/2:.4%}')
print(f'Year 6 visible net USD {shown:,}; difference from printed net USD {net[5]-shown:,}')
