net = (0,-15.172,-18.963,-4.755,-12.624,13.164,56.898,30.449,44.298,74.729,.897,77.685,101.150,63.118,106.044,111.612,86.389,139.405,167.020,121.946,163.558,218.988,172.870,248.434,121.088,87.234,138.749)
time = (0,0,.706,1.450,-.459,2.077,6.323,3.273,6.592,8.685,4.879,9.463,12.040,7.523,13.141,16.141,10.769,17.779,21.071,15.464,23.950,27.889,22.103,32.144,15.696,12.713,18.470)
vehicle = (0,0,4.689,8.715,3.413,16.813,44.870,27.047,47.859,60.340,37.120,67.665,83.406,55.464,92.345,110.297,75.490,121.069,140.245,106.352,160.852,185.394,150.636,215.732,102.684,85.056,120.229)

def present_value(flows, rate):
    return sum(value/(1+rate)**period for period,value in enumerate(flows))

def rate_of_return(flows):
    low, high = 0.0, 1.0
    for _ in range(60):
        candidate = (low+high)/2
        if present_value(flows,candidate)>0:
            low = candidate
        else:
            high = candidate
    return (low+high)/2

for name, flows in (('Base',net),('No time benefits',tuple(n-t for n,t in zip(net,time))),('20 percent less vehicle savings',tuple(n-.2*v for n,v in zip(net,vehicle)))):
    print(f'{name}: 2015 NPV USD {present_value(flows,.12):.3f}m, IRR {rate_of_return(flows):.3%}')
