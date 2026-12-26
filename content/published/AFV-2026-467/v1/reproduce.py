base = 2.9
for endpoint in (1.7, 1.5):
    print(f'Annual EUR billions: {endpoint:.1f}, decline {(base - endpoint) / base:.2%}')
print(f'Modeled aggregate financing gap in EUR billions: {114.8 - (97.1 - 1.7):.1f}')
