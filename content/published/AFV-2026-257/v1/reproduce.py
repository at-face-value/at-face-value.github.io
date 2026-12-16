"""Check the unique match of IEG ICRR0024479 p. 11 to ICR00006525 Tables 3 and 5."""
from decimal import Decimal

# The ICR repeats these category averages in printed pages 9 and 38.
source_rows = [
    ("Road improvement", "282.27", "38.91"),
    ("Streetlight", "205.7", "14.27"),
    ("Drainage system", "142.07", "9.86"),
    ("Market", "108.5", "8.52"),
    ("Serviced land", "235.63", "20.74"),
    ("Public and commercial toilets", "48.7", "4.64"),
    ("Green areas and parks", "91.15", "6.44"),
]
review_pair = Decimal("282.27"), Decimal("38.91")
pair_matches = [
    category for category, irr, ratio in source_rows
    if (Decimal(irr), Decimal(ratio)) == review_pair
]
assert pair_matches == ["Road improvement"]
print(f"IEG output bullet: {review_pair[0]}% economic IRR, {review_pair[1]} BCR")
print(f"Matching ICR category: {pair_matches[0]} ({len(pair_matches)} of {len(source_rows)})")
print("Separately stated average ERR (ICR paragraph 28): 146.40%")
