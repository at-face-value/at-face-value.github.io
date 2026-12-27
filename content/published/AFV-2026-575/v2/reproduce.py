low, high = -.00080,-.00056
for label,point in [('Participant',-.00006),('Provider',-.0006)]:
    print(f'{label} point {point:.5f} in displayed interval: {low <= point <= high}')
print(f'Rounded unadjusted mean difference: {.9815-.9820:.5f}')
