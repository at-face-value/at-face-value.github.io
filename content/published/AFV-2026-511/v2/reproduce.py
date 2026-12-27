from math import sqrt
count_high, count_low, average, reported_sd = 101,936,332,450
weight_factor = sqrt(count_low/count_high)
print(f'Minimum population SD at mean 332 percent: {(average-100)*weight_factor:.2f} percentage points')
print(f'Maximum mean with SD 450 points: {100+reported_sd/weight_factor:.2f} percent')
