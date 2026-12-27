cost = 6413
treated, control = 118,43
nt,nc = 247,160
raw = treated-control
aligned = treated-control*nt/nc
print(f'Raw arm total difference {raw}; USD per unit {cost/raw:.2f}')
print(f'Equivalent-size descriptive difference {aligned:.2f}; USD per unit {cost/aligned:.2f}')
