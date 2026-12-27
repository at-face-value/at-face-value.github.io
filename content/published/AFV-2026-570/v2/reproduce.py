maintenance = 63
summary, detailed = 122,146
print(f'Displayed cost gap GBP {detailed-summary}m')
for name,value in [('Summary',summary),('Evaluation',detailed)]:
    print(f'{name}: GBP {value}m construction, GBP {value+maintenance}m including unchanged maintenance forecast')
