pack,bags,fx,benefit,government = 400,6,17.782,121708131,202451918
unit = pack / bags / fx
target = 1024434 * bags * 50 / 1000
print(f'Literal displayed ZMW 400 in USD: {pack/fx:.2f}')
print(f'Full contribution allocated per 50 kg, ZMW {pack/bags:.2f}, USD {unit:.2f}')
print(f'Target-equivalent tonnes: {target:,.1f}')
print(f'Displayed ratio from components: {benefit/237180208:.4f}')
print(f'Conditional ratio from upper full-pack allocation: {benefit/(government+unit*20*307330):.4f}')
