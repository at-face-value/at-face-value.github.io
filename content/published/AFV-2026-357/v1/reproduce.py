from statistics import mean
gross = (639.85, 479.89, 799.82)
net = (627.64, 467.68, 787.61)
for b, n in zip(gross, net):
    print(f"Option 1 terminal value AUDm {n-b+17.01:.2f}")
print(f"Option 1 weighted net AUDm {mean(net):.6f}; printed {627.42:.2f}")
print(f"Option 2 weighted gross AUDm {mean((157.15, 117.87, 196.44)):.6f}; printed {157.41:.2f}")
print(f"Option 1 reduction using historical gross AUDm {639.85-365.98:.2f}")
print(f"Option 1 reduction using reconstructed historical net AUDm {mean(net)-365.98:.2f}")
