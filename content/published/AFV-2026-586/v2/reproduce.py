total, recipients, cyp, stated = 3278000,168206,1.66,4.28
average=total/recipients
print(f'Displayed programme average USD {average:.4f} per recipient')
print(f'If used as numerator: USD {average/cyp:.2f} per additional CYP')
print(f'Numerator implied by reported ratio: USD {cyp*stated:.2f} per recipient')
