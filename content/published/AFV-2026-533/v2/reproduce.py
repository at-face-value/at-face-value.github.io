t,c = 421,547.50
print(f'Active referral cost reduction relative to control: {1-t/c:.2%}')
print(f'Control cost premium relative to referral: {c/t-1:.2%}')
print(f'Conditional extra cost per additional verified six-month abstinence: USD {(17684/563-13146/530)/(42/563-24/530):.2f}')
