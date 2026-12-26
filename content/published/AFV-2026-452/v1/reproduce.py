allocation = 13 * 260000
spent = allocation - 596651
for count in (690, 570):
    print(f'{count} entries: allocated AUD {allocation/count:,.2f}; spent AUD {spent/count:,.2f}')
print(f'Allocation premium over spend: {allocation/spent-1:.2%}')
