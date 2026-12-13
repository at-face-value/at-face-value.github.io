"""Reproduce displayed-value WKWO SROI checks (NZD millions)."""
from decimal import Decimal as D

social_value = D('1403')
cost = D('231.4')
reported_ratio = D('7.06')
scoped_cost = D('156.7') + D('74.7')
whole_programme = scoped_cost + D('8.4') + D('8.1')

assert scoped_cost == cost
assert whole_programme == D('247.9')
ratio = social_value / cost
net_interpretation = D(1) + ratio
implied_gross = reported_ratio * cost
rounding_low = (social_value-D('0.5')) / (cost+D('0.05'))
rounding_high = (social_value+D('0.5')) / (cost-D('0.05'))
print(f'Scoped build plus infrastructure cost: NZ${scoped_cost}m')
print(f'Whole programme funding, outside SROI scope: NZ${whole_programme}m')
print(f'Displayed social value / scoped cost: {ratio:.6f}:1')
print(f'Printed SROI: {reported_ratio}:1')
print(f'If 1,403m is net value, (value+cost)/cost: {net_interpretation:.6f}:1')
print(f'Gross value implied by printed SROI: NZ${implied_gross}m')
print(f'Difference from displayed social value: NZ${implied_gross-social_value}m')
print(f'Ratio difference, printed minus displayed quotient: {reported_ratio-ratio:.6f}')
print(f'Nearest displayed-unit rounding envelope: {rounding_low:.6f}--{rounding_high:.6f}:1')
assert not (rounding_low <= reported_ratio <= rounding_high)
