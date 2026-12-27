central, local = 7/24,11/14
print(f'Crude risks: {central:.2%} and {local:.2%}')
print(f'Crude absolute difference: {(local-central)*100:.2f} percentage points')
print(f'Crude relative risk reduction: {1-central/local:.2%}')
print(f'Crude odds ratio: {(7/17)/(11/3):.3f}; adjusted odds reduction: {1-.10:.0%}')
