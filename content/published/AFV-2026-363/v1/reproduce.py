printed_alpha, printed_beta = .64, 116
m = 5.2/14.6
s = m*.10
k = m*(1-m)/s**2-1
literal = printed_alpha/(printed_alpha+printed_beta)
rounded = 64/(64+116)
annual = 73.14
assert round(rounded,3) == .356 and literal < .01
print(f"Coverage mean with printed shapes: {literal:.8f}")
print(f"Coverage mean from underlying ratio: {m:.8f}; fitted shapes {m*k:.4f}, {(1-m)*k:.4f}")
print(f"Coverage mean with rounded fitted shapes: {rounded:.8f}")
print(f"Annual drug payer cost from ratio CAD {annual*m:.4f}; literal shapes CAD {annual*literal:.4f}")
