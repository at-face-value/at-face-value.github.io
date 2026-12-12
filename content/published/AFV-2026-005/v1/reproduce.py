"""AFV-2026-005: reproduce report arithmetic from printed Tables 4.2 and 4.5."""
from decimal import Decimal as D

training_components = [15570, 9595, 90041, 6994]
training_years = [29001, 50478, 42721]
benefit = D(968550)
reported_training = D(112605)
other_cost = D(281822 + 15992)
assert sum(training_components) == sum(training_years) == 122200
for label, training in [("reported", reported_training), ("components", D(sum(training_components)))]:
    cost = training + other_cost
    print(label, "training", training, "aggregate_cost", cost,
          "BCR", benefit / cost, "net_benefit", benefit - cost)
