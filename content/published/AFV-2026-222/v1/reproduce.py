values=(53234,64376,102754)
for mean in (sum(values)/3,734554.67):
 print(f"Mean {mean:.2f}; per child {mean/1238000:.6f}; 2024 cost per SD {2064819.01/mean:.2f}; 2011 cost per SD {1508454.64/mean:.2f}")
print(f"Combined {sum(values)}; 2011 gender cost per SD {1508454.64/values[1]:.2f}")
english=(37261.57,31672.34,45127.90)
print(f"Table 17 mean {sum(english)/3:.2f}, combined {sum(english):.2f}")
