a, b = 4.6467, 0.000069
hours = a / (2 * b)
tonnes = a * hours - b * hours**2
reported_hours, reported_tonnes = 53534, 132832
print(f'Displayed coefficients imply {hours:,.2f} hours and {tonnes:,.2f} tonnes')
print(f'Coefficients implied by the reported peak: {2 * reported_tonnes / reported_hours:.7f}, {reported_tonnes / reported_hours**2:.9f}')
