from decimal import Decimal as D

rows = {
    'national': (D('0.5817'), D('0.5856'), D('-0.0039')),
    'Kure': (D('1.1842'), D('1.1922'), D('-0.0080')),
    'lower incidence': (D('0.4314'), D('0.4285'), D('-0.0029')),
}
for label, (screen, no_screen, printed) in rows.items():
    reconstructed = screen - no_screen
    print(f'{label}: screening {screen}, no screening {no_screen}, reconstructed increment {reconstructed}, printed increment {printed}')
lower = rows['lower incidence']
low = (lower[0]-D('0.00005')) - (lower[1]+D('0.00005'))
high = (lower[0]+D('0.00005')) - (lower[1]-D('0.00005'))
print(f'lower-incidence rounding interval for arm difference: ({low}, {high})')
print(f'fracture events per 1000 implied by displayed arms: {(lower[0]-lower[1])*1000}')
print(f'ICER from rounded cost and QALY increments: {D(2271)/D("0.0021"):.0f} JPY/QALY')
print(f'QALY increment implied by printed ICER: {D(2271)/D(1055095):.8f}')
