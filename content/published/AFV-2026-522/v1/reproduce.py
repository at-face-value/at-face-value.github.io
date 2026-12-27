from decimal import Decimal as D
sectors = ('83906243.62','81698184.58','44161180.85','44161180.85','24288649.47','22080590.43','22080590.43','19872531.38','17664472.34','15456413.30','13248354.26','13248354.26','11040295.21')
channels = ('195559107.32','43023003.61','39111821.46','134935784.05')
work = (839,521,227,378,71,60,130,141,9,88,60,99,108)
print(f'Table sector sum EUR {sum(map(D,sectors)):,.2f}; gap EUR {sum(map(D,sectors))-D("412629716.45"):,.2f}')
print(f'Figure channel sum EUR {sum(map(D,channels)):,.2f}')
print(f'Table work units {sum(work):,}; gap to prose {2896-sum(work)}')
