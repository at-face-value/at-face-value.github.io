odds_ratio = 1.21
for probability in (.10,.30,.60):
    odds = probability/(1-probability)*odds_ratio
    new = odds/(1+odds)
    print(f'Illustrative baseline {probability:.0%} maps to {new:.2%}, change {(new-probability)*100:.2f} percentage points')
