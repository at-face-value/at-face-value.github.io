for label, cost, ratio in (('Reported comparison',7685,258476),('Complete-case comparison',7828.82,195675)):
    print(f'{label}: implied QALY gain {cost/ratio:.5f}')
