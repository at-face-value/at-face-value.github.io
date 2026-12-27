for year, months, days in [(2023,3725,365),(2024,3847,366),(2025,3901,365)]:
    literal = months*days
    census_proxy = months/12*days
    print(f'{year}: published divisor {literal:,.1f}; mean-census daily proxy {census_proxy:,.1f}; conditional rate multiplier {literal/census_proxy:.1f}')
