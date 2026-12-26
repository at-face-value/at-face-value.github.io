count = 62
mean = 559268.78
headline = 30.7e6
reconstructed = count * mean
print(f'Reconstructed rand total: {reconstructed:,.2f}')
print(f'Difference from rounded headline: {reconstructed - headline:,.2f}')
print(f'Subgroup-weighted rand total: {40 * 539970.24 + 22 * 594357.04:,.2f}')
print(f'Implied count at reported mean: {headline / mean:.3f}')
print(f'Implied mean cost for 62 episodes: {headline / count:,.2f}')
