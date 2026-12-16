"""Published COPD adherence and utility inputs."""
from math import exp, log

for month in (0, 6, 12, 60):
    comparator = .70 * exp(-.027 * month)
    for label, sign in (("main displayed FF", 1), ("Supplement S1 FF", -1)):
        adherence = .74 * exp(sign * .0217 * month)
        print(f"{month:2} {label}: FF={adherence:.6f}, BGF={comparator:.6f}, RR={.82*comparator/adherence:.6f}")
print(f"Month where main FF reaches 100%: {-log(.74)/.0217:.6f}")

inputs = (1, .52, 52.7, 1.15, .08, 1.89, 27.3)
main = (.688, .057, .003, -.029, -.020, -.010, -.003)
supplement = (.612, .0214, .0032, -.0241, -.0418, -.0187, .0041)
for label, coefficients in (("main", main), ("Supplement S2", supplement)):
    utility = sum(value * coefficient for value, coefficient in zip(inputs, coefficients))
    print(f"{label}: example utility {utility:.6f}; BMI +5 change {5*coefficients[-1]:+.6f}")
