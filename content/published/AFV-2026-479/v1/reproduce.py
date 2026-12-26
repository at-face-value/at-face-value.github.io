for name, years_cases, costs in (('Urban', 144000, 2000000), ('Rural', 108000, 710000)):
    for duration in (.014, 5 / 365):
        dalys = years_cases * .11 * duration * 10
        print(f'{name}: DALYs {dalys:.2f}, USD per DALY {costs / dalys:.2f}')
