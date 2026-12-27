from decimal import Decimal as D
sample, enrolled = 110,1372
sample_savings = D('1804.77')
print(f'Conditional extrapolation with observed case mix and acceptance: BRL {sample_savings*enrolled/sample:,.2f}')
print(f'Published eligible-case projection: BRL {D("37081.08"):,.2f}')
