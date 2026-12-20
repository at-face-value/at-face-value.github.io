from decimal import Decimal as D

# Lloyd et al., Supplement eTable 8. Monetary units: 2023 Australian dollars.
salary = D(105178)
published = salary/520
literal = salary/(10*5*52)
print(f"Published count and allocated cost per review: 520, AUD {published:.2f}")
print(f"Stated daily throughput over a five-day 52-week year: {10*5*52}, AUD {literal:.2f}")
print(f"Change using exact quotient of the published annual salary: AUD {published-literal:.2f}")
print(f"Difference versus the displayed AUD 202 amount: AUD {202-literal:.2f}")
print(f"At 10 reviews per day, 520 reviews correspond to {520/10:.0f} working days.")
