annual = [-21461910.33779004,-6136742.53474617,-55341029.81912694,-84351867.42627361,-29587953.244531244,-461801.889555552,50973623.71214149,50973623.71214149,46304809.07549256,49417352.16659186,48898594.98474197,48206918.74227547,48840955.297869764,48648823.00829573,48565565.68281366,48685114.66299306,48633167.7847008,48627949.376835845,48648743.9415099,48636620.36768219,48755701.22867598,48758975.17928937,48756408.92521583,48757028.44439374,48757470.84963298]

def present(values, rate):
    return sum(amount/(1+rate)**i for i, amount in enumerate(values, 1))

def irr(values):
    low, high = 0.0, 1.0
    for _ in range(75):
        mid = (low+high)/2
        if present(values, mid)>0:
            low=mid
        else:
            high=mid
    return (low+high)/2

for n in (20,25):
    print(f'{n} entries: IRR {irr(annual[:n]):.6%}; period-one NPV at 10% USD {present(annual[:n],.1):,.2f}')
print(f'Extra five period NPV at 10% USD {present(annual,.1)-present(annual[:20],.1):,.2f}')
