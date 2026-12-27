rate = 47.89
for rup in (203.54,791.98,407.08,212):
    print(f'INR {rup:.2f} at the stated rate equals USD {rup/rate:.2f}')
mixed = .89*203.54+.11*791.98
print(f'Ready-made INR per logMAR change: {203.54/.50:.2f} at own outcome, {203.54/.56:.2f} at custom outcome')
print(f'Mixed INR per logMAR change: {mixed/.56:.2f} at .56 or {mixed/.50:.2f} at .50')
