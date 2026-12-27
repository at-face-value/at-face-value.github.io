"""Reconstruct the claims from independently transcribed primary-source values."""
from decimal import Decimal as D

def report(label, *values):
    print(label, *(str(v) for v in values), sep=' | ')

def d(s):
    return D(str(s))

for people, cases, shown in [(3000,987,'7113753.24'),(6000,1973,'14220298.85'),(9000,2961,'21341259.45')]:
    gross=cases*D('7207.45')
    screening=people*D('76.87')
    report('Croatia',people,gross,screening,gross-screening,D(shown)-gross,gross-4*screening)
report('Croatia footnote mechanical product at medium uptake',1973*D('76.87')*D('5060.65'))

# Published historical crude odds and hypothetical long-run scenario.
print(f'Crude odds ratio: {22*27/(4*5):.1f}; combined prevalence {27/58:.2%}')
print(f'Scenario cases: {6000*.47:.0f}; cases under a 70 percent reduction: {6000*.47*.70:.0f}')
