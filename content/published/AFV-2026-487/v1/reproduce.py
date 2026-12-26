spending = sum((23.39, 26.32, 5.12, 7.31, 10.23, .73))
print(f'Figure component sum, EUR million: {spending:.2f}')
for count in (64000, 74000):
    print(f'Count {count}, implied EUR per visitor {spending * 1e6 / count:.2f}')
