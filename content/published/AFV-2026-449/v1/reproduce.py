civil_benefits = 129839140
civil_costs = 28554505
court_value = 47772288
for description, adjustment in (("as reported", 0), ("one event", court_value / 2), ("exclude line", court_value)):
    print(f"{description}: ratio {(civil_benefits - adjustment) / civil_costs:.4f}")
