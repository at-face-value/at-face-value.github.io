benefit, cost, net, investment = 4888755, 1566115, 1719470, 1500000
difference = benefit-cost-net
assert difference == 1603170
print(f"Gross less cost USD {benefit-cost:,}; reported USD {net:,}; gap USD {difference:,}")
print(f"Gap after nominal investment USD {difference-investment:,}; implied all-in cost USD {benefit-net:,}")
print(f"Display BCR {benefit/cost:.6f} and NPV-consistent BCR {benefit/(benefit-net):.6f}")
