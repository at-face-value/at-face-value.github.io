qualified, other = 3715,1261
share = qualified/(qualified+other)
q_kwh, other_kwh = 73.45*60,38.02*72
print(f'Eligible share of verified analytic subset: {share:.4%}')
for weight in (share,.5):
    print(f'{weight:.4%} weighting: {weight*q_kwh+(1-weight)*other_kwh:,.2f} modeled kWh')
