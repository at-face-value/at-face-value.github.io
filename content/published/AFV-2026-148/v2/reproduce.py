from decimal import Decimal as D

# Wignadasan et al., Table 3, main Methods and Results.
mean_ro, mean_co = D(6517), D(6204)
print(f"Difference between Table 3 arm means: GBP {mean_ro-mean_co:.0f}")
print(f"Rounding range: GBP {mean_ro-mean_co-1:.0f} to {mean_ro-mean_co+1:.0f}")
print(f"Difference of aggregate costs divided by 100: GBP {(D(651674)-620416)/100:.2f}")
print(f"Difference between Table 3 arm medians: GBP {6371-5958}")
print(f"Published ex-robotic-cost comparison: GBP {5805-6204}")
delta_qaly = D(".052")
print(f"Ratio using the arm means: GBP {(mean_ro-mean_co)/delta_qaly:,.2f}/QALY")
print(f"Ratio using the reported difference-column amount: GBP {D(62)/delta_qaly:,.2f}/QALY")
