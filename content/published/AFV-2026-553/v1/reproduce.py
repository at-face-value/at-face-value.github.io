quantity, price, capital = 1100, 350, 6150000
for revenue in (quantity*price,354000):
    net = revenue+794000+235000-202000-891000
    print(f'Product revenue EUR {revenue:,}; annual net EUR {net:,}; simple payback {capital/net:.2f} years')
