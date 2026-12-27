program, comparator = (30263,17191),(32220,10279)
for label,(cost,earnings) in zip(["Supported","Conventional"],[program,comparator]):
    print(f"{label} mean-cost-to-mean-earnings ratio {cost/earnings:.4f}")
print(f"Cost-per-job number divided by supported participant earnings {33403/17191:.4f}")
