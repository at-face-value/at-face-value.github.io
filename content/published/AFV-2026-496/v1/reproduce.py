values = {'food':9669864960,'supplies and serums':59994741216,'medicines':572555346781}
total = sum(values.values())
for name, value in values.items():
    print(f'{name}: CLP {value:,} ({value/total:.2%})')
print(f'Total: CLP {total:,}')
print(f'Category gap: CLP {values["supplies and serums"]-values["food"]:,}')
