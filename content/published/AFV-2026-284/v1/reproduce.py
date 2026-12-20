year_heat = 300 * 8760
pv_heat = sum(year_heat / 1.03 ** year for year in range(1, 26))
print('Heat pump cost per kWh Eq18 and discounted output illustration',
      3960000 / (25 * year_heat), 3960000 / pv_heat)
