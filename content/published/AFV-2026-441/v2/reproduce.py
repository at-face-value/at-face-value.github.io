def npv(series, initial=0):
    return initial + sum(value / 1.1**year for year, value in enumerate(series, 1))

appraisal = [0, 31423669, 73385525, 100272535, 127042994, 138309167,
             141602242, 144895318, 148188393, 151481469, 154774544, 158067619,
             161360695, 164653770, 167946846, 171239921, 174532996, 181119147,
             184412223, 187705298, 190998373, 197584524, 200877600, 207463750,
             210756826]
completion = [45168731, 92438333, 94539204, 96640076, 98740947, 100841818,
              102942689, 105043561, 107144432, 109245303, 111346174, 115547917,
              117648788, 119749659, 121850530, 126052273, 128153144, 132354886,
              134455757]
before = npv(appraisal, -8200000)
after = npv([0] * 6 + completion, -9270000 / 1.1**7)
up_front = npv([0] * 6 + completion, -9270000)
print(f'Using printed dates: USD {before:,.2f} and USD {after:,.2f}')
print(f'Delayed case as share of appraisal: {after / before:.2%}')
print(f'Completion cost at year zero instead: USD {up_front:,.2f}, ratio {up_front / before:.2%}')
print(f'Discount appraisal series one year late: USD {before / 1.1:,.2f}')
print(f'Completion after shifting cost and shortening sequence: USD {npv([-9270000] + completion):,.2f}')
