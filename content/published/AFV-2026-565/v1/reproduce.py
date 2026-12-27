treated_drop, control_drop, adjusted = 18.3,11.8,6.6
print(f'Unadjusted additional trial decline: {treated_drop-control_drop:.1f} mm Hg')
print(f'Reported adjusted additional decline: {adjusted:.1f} mm Hg')
print(f'Within published 5-to-less-than-9-mm-Hg higher-cost range: {5 <= adjusted < 9}')
