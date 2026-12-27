baseline=75331272
cost_only=31622231
benefit_only=-15132796
print('Cost-only NPV USD:',cost_only)
print('Benefit-only NPV USD:',benefit_only)
print('Joint NPV USD:',cost_only+benefit_only-baseline)
print('Cost-only EIRR:',7.21,'benchmark:',6.0)

base_case = 75331272
from_downside = (base_case - 31622231) / 2
from_upside = 291134702 - 269280181
print(f'Common cost effects: USD {from_downside:.2f}, {from_upside:.2f}; conditional NPV {base_case + from_downside:.2f}')
