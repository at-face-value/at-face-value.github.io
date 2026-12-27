from decimal import Decimal as D
initial, alternative = D(476052),D(437222)
share_initial, share_alternative = D("7.4"),D("6.6")
print(f"Relative change in spending level {(alternative/initial)-1:.4%}")
print(f"Change in GDP share {share_alternative-share_initial} percentage points")
print(f"Relative change in GDP share {(share_alternative/share_initial)-1:.4%}")
print("Capital tax consumption: 0.8%, 0.5%, 0.3%; investment: 1.7%, 1.4%, 0.7%")
