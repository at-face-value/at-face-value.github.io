gross_upper, table_cost, alternate = 250,.81,270
print(f'If displayed numbers were exact USD billions, net upper {gross_upper-table_cost:.2f}')
print(f'Rounded to two significant digits: {gross_upper-table_cost:.2g} billion')
print(f'Illustrative gap from alternate text {alternate-(gross_upper-table_cost):.2f} billion')
