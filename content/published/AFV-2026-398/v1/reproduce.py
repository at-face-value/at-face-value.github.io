benefits, initiative, other = 4394874606,889071546,0
roi = (benefits-other)/initiative
assert round(roi,2) == 4.94
try:
    (benefits/other)/initiative
except ZeroDivisionError:
    print("Printed label is undefined at zero non-initiative costs.")
else:
    raise AssertionError("Expected zero divisor")
print(f"Methods ROI {roi:.6f}; BCR {benefits/(initiative+other):.6f}")
