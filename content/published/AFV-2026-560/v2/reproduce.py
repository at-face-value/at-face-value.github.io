p, ratio = .0537, 1.49
odds = p/(1-p)*ratio
print(f'Risk ratio applied to baseline: {p*ratio:.4%}')
print(f'Odds ratio applied to baseline: {odds/(1+odds):.4%}')
