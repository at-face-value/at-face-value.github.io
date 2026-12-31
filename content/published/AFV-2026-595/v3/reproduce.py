from decimal import Decimal as D
bins = [170,123,22,3,1,0,1,1]
matched, unmatched = 321,91
assert sum(bins) == matched and matched+unmatched == 412
print(f"Matched products {matched/412:.2%}, unmatched {unmatched/412:.2%}")
print(f"Order count {12236+1958:,}; higher matched-price orders {11715/12236:.2%}")
recorded, difference = D("83.9"), D("33.1")
print(f"Estimated difference as share of recorded spending {difference/recorded:.2%}")
print(f"Central-award valuation implied by rounded aggregates S/ {recorded-difference}m")
