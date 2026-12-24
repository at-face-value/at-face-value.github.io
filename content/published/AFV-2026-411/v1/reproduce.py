main, sensitivity = (-182,1060),(124,754)
assert main[0] < 0 < main[1] and sensitivity[0] > 0
assert round(439/.026) == 16885
print(f"Main interval width GBP {main[1]-main[0]}; sensitivity width GBP {sensitivity[1]-sensitivity[0]}")
print(f"Lower-end difference GBP {sensitivity[0]-main[0]}; point ICER GBP {439/.026:.6f}")
