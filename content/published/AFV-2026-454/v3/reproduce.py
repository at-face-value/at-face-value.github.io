rate = 0.02945
spending = 452.1
budget = 217628.96 - 64890.72
print(f"Methods to figure rate ratio: {.2945/rate:.1f}")
print(f"THB billion implied by USD 452.1m: {spending/rate/1000:.3f}")
print(f"USD million implied by THB 15.0bn: {15000*rate:.2f}")
print(f"Table S4 share: {spending/4874.7:.3%}")
print(f"Medical capitation USD million: {165525.15*rate:.1f}")
print(f"UCS excluding salaries THB million: {budget:.2f}")
print(f"Share excluding salaries: {spending/(budget*rate):.4%}")
print(f"Share including separate contingency: {spending/((budget+5924)*rate):.2%}")
print(f"Spending growth from 2018: {spending/260-1:.2%}")
