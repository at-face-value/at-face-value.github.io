base, assumed, impact = 144,.25,48
proportional=base*assumed
print(f"Same-year proportional loss USD {proportional:.2f}m")
print(f"Implied value share {impact/base:.2%}; implied loss severity at 25% of visitors {impact/proportional:.4f} times the average")
print(f"If projected from 2014 to 2022 at 3.6%: USD {proportional*1.036**8:.2f}m")
