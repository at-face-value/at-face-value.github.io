"""Independently reproduce signed incremental SROI from published scenario cells."""
from fractions import Fraction

base_value=(9004,8729,276)
base_cost=(419,233,186)
scenario_value=(8575,8729,-154)
scenario_cost=(419,233,186)
for row in (base_value,base_cost,scenario_value,scenario_cost):
    assert row[0]-row[1]==row[2] or abs((row[0]-row[1])-row[2])<=1
base=Fraction(base_value[2],base_cost[2])
scenario=Fraction(scenario_value[2],scenario_cost[2])
print('base SROI from published difference cells',float(base))
print('displacement SROI from published difference cells',float(scenario))
print('displacement FiN NPV',scenario_value[0]-scenario_cost[0])
print('displacement UC NPV',scenario_value[1]-scenario_cost[1])
print('incremental NPV from published differences',scenario_value[2]-scenario_cost[2])
print('gross FiN/UC benefit-cost ratios',float(Fraction(8575,419)),float(Fraction(8729,233)))
assert round(float(base),2)==1.48
assert round(float(scenario),2)==-0.83
assert scenario_value[2]-scenario_cost[2]==-340

# Publisher Table 5 totals and Table 7 reported weighted incremental cost.
participant = 225389/130 + 863379/126
fin_total = participant + 50804/138 + 6325/126
usual_total = 171129/103 + 704336/102 + 8467/116 + 8796/99
gross_increment = fin_total - usual_total
print(f"Displacement base {participant:.5f}; gross difference {gross_increment:.5f}")
print(f"Gross parity {100*gross_increment/participant:.5f}%; net parity {100*(gross_increment-186)/participant:.5f}%")
print(f"5% recalculated gross difference {gross_increment-.05*participant:.5f}")
