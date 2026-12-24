items=[45,20,10,5,13,13,40,6,33,39,17,7,10]
assert sum(items)==258
fixed=3*312000+3*130000+85*16250+3*240000+3*240000+5*65000+3*105000+2*100000+2*276250
for factor in (1+sum(items)/100,4.3):
    bounds=[(fixed+20*price)*factor*1.8/200000 for price in (270000,340000)]
    assert not bounds[0]<=405<=bounds[1]
    print(f"{factor:.2f}: {bounds[0]:.5f} to {bounds[1]:.5f}")
