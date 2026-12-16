"""Accepted-and-actioned count and ROI model stage input."""
accepted, published_rate = 587, .73
all_roi, accepted_roi = 27.93, 20.43
print(f"Accepted/all ROI ratio: {accepted_roi/all_roi:.6%}")
print(f"ROI if only multiplier 73% changes, published all-case ROI basis: {all_roi*published_rate:.6f}")
for total in (878, 856, 879):
    rate = accepted / total
    print(f"587/{total} = {rate:.6%}; if used for entire benefit multiplier, ROI={all_roi*rate:.6f}")
print(f"Denominator implied by exactly 73%: {accepted/published_rate:.6f}")
possible = [n for n in range(accepted, 879 + 1) if .725 <= accepted/n < .735]
print(f"Integer denominators rounding to 73%: {min(possible)}--{max(possible)}")
